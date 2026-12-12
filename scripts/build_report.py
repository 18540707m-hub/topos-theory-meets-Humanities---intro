#!/usr/bin/env python3
"""Reproducibly run the pinned Alleluia 55-metric pipeline on Dante's complete poem."""
from __future__ import annotations
import csv, gzip, hashlib, json, os, re, subprocess, sys, urllib.request
from collections import defaultdict
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
WORK = Path(os.environ.get('DANTE_WORK', '/tmp/dante-work'))
OUT = ROOT / 'data'
GUTENBERG_URL = 'https://www.gutenberg.org/files/1004/1004-h/1004-h.htm'
STYLOMETRY_COMMIT = 'cc68177538e296ee93633ce0a48f388c8b76cee2'


def clean(s): return ' '.join(s.split()).strip()

def main():
    WORK.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    source = WORK / 'divine-comedy.html'
    if not source.exists():
        req = urllib.request.Request(GUTENBERG_URL, headers={'User-Agent':'DanteToposStudy/1.0'})
        with urllib.request.urlopen(req, timeout=60) as r: source.write_bytes(r.read())
    raw = source.read_bytes(); source_sha = hashlib.sha256(raw).hexdigest()
    soup = BeautifulSoup(raw.decode('utf-8-sig'), 'lxml')
    headings = soup.find_all(['h2','h3'])
    canto_heads = [(i,h) for i,h in enumerate(headings) if re.match(r'^(Inferno|Purgatorio|Paradiso): Canto ', clean(h.get_text(' ',strip=True)))]
    if len(canto_heads) != 100: raise RuntimeError(f'Expected 100 cantos, found {len(canto_heads)}')
    sections=[]; para_id=0; group_ids=defaultdict(list); section_rows=[]
    for n,(idx,h) in enumerate(canto_heads,1):
        title=clean(h.get_text(' ',strip=True)); canticle=title.split(':',1)[0]
        ps=[]
        stop=headings[canto_heads[n][0]] if n < 100 else None
        for node in h.next_elements:
            if node is stop: break
            if getattr(node,'name',None) in ('h2','h3'): break
            if getattr(node,'name',None)=='p':
                t=clean(node.get_text(' ',strip=True))
                if t: ps.append(t); para_id += 1; group_ids[canticle].append(para_id)
        if not ps: raise RuntimeError(f'No paragraphs for {title}')
        section_rows.append((n,canticle,title,ps))
    html=['<!doctype html><html><body>']
    for n,canticle,title,ps in section_rows:
        html.append(f'<section id="chapter-{n}" data-parent="{canticle}"><h2>{title}</h2>')
        html.extend('<p>'+BeautifulSoup(p,'html.parser').get_text()+'</p>' for p in ps)
        html.append('</section>')
    html.append('</body></html>')
    input_path=WORK/'Divine_Comedy_100_Cantos.html'; input_path.write_text('\n'.join(html),encoding='utf-8')
    group_path=WORK/'canticles.csv'
    with group_path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['group_id','theme','paragraph_ids','rationale']); w.writeheader()
        for name,ids in group_ids.items(): w.writerow({'group_id':name,'theme':'','paragraph_ids':';'.join(map(str,ids)),'rationale':f'Source-defined {name} canticle, used as a structural grouping rather than an inferred theme.'})
    repo=WORK/'stylometry'
    if not repo.exists(): subprocess.run(['git','clone','https://github.com/18540707m-hub/stylometry-.git',str(repo)],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['git','-C',str(repo),'checkout','--detach',STYLOMETRY_COMMIT],check=True,stdout=subprocess.DEVNULL)
    sys.path.insert(0,str(repo)); from category_engine.finite import FiniteMap
    from category_engine.core import FreeCategory, Generator
    runout=WORK/'output'; runout.mkdir(exist_ok=True)
    cmd=[sys.executable,str(repo/'full_book_analysis.py'),'--input',str(input_path),'--output-dir',str(runout),'--model','en_core_web_sm','--expected-chapters','100','--thematic-groups',str(group_path)]
    subprocess.run(cmd,check=True)
    full_path=runout/'Full_Book_Research_Data.json'
    report=json.loads(full_path.read_text(encoding='utf-8'))
    # Explicitly instantiate the existing category engine's total maps and their composites.
    f=report['computed_features']; sentences=f['sentence']; paragraphs=f['paragraph']; cantos=f['chapter']; groups=f['group']
    sids={f"s{x['sentence_id']}" for x in sentences}; pids={f"p{x['paragraph_id']}" for x in paragraphs}; cids={f"c{x['chapter_id']}" for x in cantos}; gids={f"g{x['group_id']}" for x in groups}; book={'BOOK'}
    s_to_p=FiniteMap(frozenset(sids),frozenset(pids),frozenset((f"s{x['sentence_id']}",f"p{x['paragraph_id']}") for x in sentences))
    p_to_c=FiniteMap(frozenset(pids),frozenset(cids),frozenset((f"p{x['paragraph_id']}",f"c{x['chapter_id']}") for x in paragraphs))
    part={x['chapter_id']:x['part_id'] for x in cantos}
    c_to_g=FiniteMap(frozenset(cids),frozenset(gids),frozenset((f"c{x['chapter_id']}",f"g{part[x['chapter_id']]}") for x in cantos))
    g_to_b=FiniteMap(frozenset(gids),frozenset(book),frozenset((g,'BOOK') for g in gids))
    sentence_to_book=g_to_b.compose(c_to_g.compose(p_to_c.compose(s_to_p)))
    if len(sentence_to_book.pairs)!=len(sentences) or {v for _,v in sentence_to_book.pairs}!={'BOOK'}: raise RuntimeError('Sentence-to-book composite failed')
    # Build the typed free category on every observed containment arrow and compose a path for every sentence.
    fc=FreeCategory()
    for obj in sids|pids|cids|gids|book: fc.add_object(obj)
    sp_paths={}; pc_paths={}; cg_paths={}; gb_paths={}
    for row in sentences: sp_paths[f"s{row['sentence_id']}"]=fc.add_generator(Generator(f"sp{row['sentence_id']}",f"s{row['sentence_id']}",f"p{row['paragraph_id']}"))
    for row in paragraphs: pc_paths[f"p{row['paragraph_id']}"]=fc.add_generator(Generator(f"pc{row['paragraph_id']}",f"p{row['paragraph_id']}",f"c{row['chapter_id']}"))
    for row in cantos: cg_paths[f"c{row['chapter_id']}"]=fc.add_generator(Generator(f"cg{row['chapter_id']}",f"c{row['chapter_id']}",f"g{part[row['chapter_id']]}"))
    for gid in gids: gb_paths[gid]=fc.add_generator(Generator(f"gb{gid}",gid,'BOOK'))
    book_identity=fc.identity('BOOK'); fc.validate(book_identity)
    for row in sentences:
        sid=f"s{row['sentence_id']}"; pid=f"p{row['paragraph_id']}"; cid=f"c{row['chapter_id']}"; gid=f"g{part[row['chapter_id']]}"
        path=fc.compose(gb_paths[gid],fc.compose(cg_paths[cid],fc.compose(pc_paths[pid],sp_paths[sid])))
        fc.validate(path)
        if (path.source,path.target)!=(sid,'BOOK'): raise RuntimeError('Free-category sentence path has wrong endpoints')
    category=report['categorical_layer']
    word_mismatches=sum(not x.get('additive_count_cell_holds',True) for x in category['aggregation_two_cells'])
    # Category-theoretic evidence is reported as finite compositional checks, not as a full topos proof.
    report['category_theory_validation']={
      'engine_commit':STYLOMETRY_COMMIT,
      'finite_maps':{'sentence_to_paragraph':len(s_to_p.pairs),'paragraph_to_canto':len(p_to_c.pairs),'canto_to_canticle':len(c_to_g.pairs),'canticle_to_book':len(g_to_b.pairs),'composite_sentence_to_book':len(sentence_to_book.pairs),'all_sentence_paths_reach_book':True,'free_category_generators':len(fc.generators),'composite_paths_validated':len(sentences),'book_identity_validated':book_identity.source=='BOOK' and book_identity.target=='BOOK','interpretation':'Total finite maps and their composition were instantiated with category_engine/finite.py; all containment generators and sentence-to-book paths were instantiated and validated with category_engine/core.py.'},
      'free_category':'The source repository also defines typed generators, identity paths, path validation, and composition in category_engine/core.py; the containment hierarchy is a free category on its typed graph.',
      'higher_cells':{'pipeline_candidate_2_cells':len(category['aggregation_two_cells']),'pipeline_candidate_3_cells':len(category['candidate_3_cells']),'scope':'Candidates and globular boundaries only; source CellStore explicitly does not implement a full higher category.'},
      'word_count_boundary_check':{'sentence_to_paragraph_additive_mismatches':word_mismatches,'interpretation':'These are tokenizer/sentence-segmentation disagreements in the reused pipeline. The relevant 2-cells remain candidates; this count is displayed as a limitation.'},
      'topos_status':'This computation is category-theoretic stylometry, not a constructed Grothendieck topos or infinity-topos.'}
    report['source']={**report.get('source',{}),'literary_source':GUTENBERG_URL,'literary_source_sha256':source_sha,'translator':'Henry Wadsworth Longfellow','source_scope':'All 100 cantos of Inferno, Purgatorio, and Paradiso; canto-level chapter field; ebook paragraph segmentation.'}
    report['method']={**report.get('method',{}),'upstream_repository':'https://github.com/18540707m-hub/stylometry-','upstream_commit':STYLOMETRY_COMMIT,'model':'spaCy en_core_web_sm','reproducible_command':'python full_book_analysis.py --input Divine_Comedy_100_Cantos.html --output-dir output --model en_core_web_sm --expected-chapters 100 --thematic-groups canticles.csv'}
    gz=OUT/'divine-comedy-stylometry.json.gz'
    with gzip.open(gz,'wt',encoding='utf-8',compresslevel=9) as fobj: json.dump(report,fobj,ensure_ascii=False,separators=(',',':'))
    summary={'work':'The Divine Comedy','edition':'Henry Wadsworth Longfellow translation (Project Gutenberg ebook 1004)','source_url':GUTENBERG_URL,'source_sha256':source_sha,'upstream_repository':'https://github.com/18540707m-hub/stylometry-','upstream_commit':STYLOMETRY_COMMIT,'model':'spaCy en_core_web_sm','scope':{'canticles':{'Inferno':34,'Purgatorio':33,'Paradiso':33},'cantos':100,'paragraph_segments':len(paragraphs),'sentences':len(sentences),'words':report.get('scope',{}).get('book_word_count')},'metrics_registered':len(report['registry']),'metric_counts_by_scale':{'chapters':report.get('scope',{}).get('chapter_count'),'paragraphs':report.get('scope',{}).get('paragraph_count'),'sentences':report.get('scope',{}).get('sentence_count')},'candidate_2_cells':len(category['aggregation_two_cells']),'candidate_3_cells':len(category['candidate_3_cells']),'sentence_to_paragraph_word_count_mismatches':word_mismatches,'category_theory_validation':report['category_theory_validation'],'data_file':'data/divine-comedy-stylometry.json.gz','compression':'gzip; decompress to recover full JSON'}
    (OUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'summary':summary,'compressed_bytes':gz.stat().st_size},ensure_ascii=False))

if __name__=='__main__': main()
