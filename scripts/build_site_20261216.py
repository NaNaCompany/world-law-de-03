"""Build additive original German snapshots from reviewed retained fragments."""
from pathlib import Path
from source_projection import escape
import hashlib,json,re,subprocess,sys,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];BASE='https://nanalab.kr/world-law-de-03/'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def sha(b):return hashlib.sha256(b).hexdigest()
registry=load(ROOT/'content/documents.json');documents=registry['documents'];release=load(ROOT/'content/release.json')
assert len(documents)==registry['totalDocuments'] and len({d['id'] for d in documents})==len(documents)

new_part=load(ROOT/'catalog-shards/de03-new-official-notice-20261216.json');assert new_part['totalDocuments']==1 and new_part['documents']==documents[1558:1559]
assert sha((ROOT/'catalog-shards/de03-new-official-notice-20261216.json').read_bytes())=='ee182bede91e62bac89c2dd0a61e41c2ad3d03ffb6936829971fce7214815aa1'
assert sha(json.dumps(documents[:1558],ensure_ascii=False,separators=(',',':')).encode('utf-8'))=='f1bb187532a8f07ccdd0bf1c4cdc4ccabcdad2fd897c1c8f301e90607ad6d114','All previous1558records unchanged'
initial=load(ROOT/'catalog-shards/de03-20261213-batch11.json');assert initial['totalDocuments']==500 and initial['documents']==documents[:500] and len(documents)==1559
assert sha((ROOT/'catalog-shards/de03-20261213-batch11.json').read_bytes())=='607a949c3c0d4ee483f5ab331be49e1fc3a3437d08f953c4d1fdcc394b2c0495'
assert sha((ROOT/'content/semantic-layout-review-batch11.json').read_bytes())=='3d0c6f6138fb73aefe757fbd9b0db7dbb127d1ca135694d44c98f29ac0bc0265'
part12=load(ROOT/'catalog-shards/de03-20261213-batch12.json');assert part12['totalDocuments']==500 and part12['documents']==documents[500:1000] and len(documents)==1559
assert sha((ROOT/'catalog-shards/de03-20261213-batch12.json').read_bytes())=='f17ce048f568f893002ed239b1754f6accb84c5f6f4ccc52e80a8be3603b17ab'
assert sha((ROOT/'content/semantic-layout-review-batch12.json').read_bytes())=='ffa9a617ef950bb14f90c62cb440f7d59adca9c7bff95ad6ea07b094e69a7970'
part13=load(ROOT/'catalog-shards/de03-20261213-batch13.json');assert part13['totalDocuments']==500 and part13['documents']==documents[1000:1500] and len(documents)==1559
assert sha((ROOT/'catalog-shards/de03-20261213-batch13.json').read_bytes())=='4a81f5c720b4e3d59c164ede0f4bf107a37d217908cbb161ae3e36494349d011'
assert sha((ROOT/'content/semantic-layout-review-batch13.json').read_bytes())=='974c05ffb3d82584b23bde99124b9ba96efb0523679276516f3804e732255cba'
part14=load(ROOT/'catalog-shards/de03-20261213-batch14.json');assert part14['totalDocuments']==55 and part14['documents']==documents[1500:1555] and len(documents)==1559
assert sha((ROOT/'catalog-shards/de03-20261213-batch14.json').read_bytes())=='baedac9d4c5a6778962353212dfaff4a103d1d798b66a0a4e29a89a05f0fe411'
assert sha((ROOT/'content/semantic-layout-review-batch14.json').read_bytes())=='47755e9aeee8ffeae6f5e2c96322eb3df87d8a243bde63b9e21980698db78bf9'
recovery=load(ROOT/'catalog-shards/de03-official-announcement-recovery-20261214.json');assert recovery['totalDocuments']==3 and recovery['documents']==documents[1555:1558] and recovery['newOfficialSourceSnapshots']==recovery['newLegalAmendments']==0
assert sha((ROOT/'catalog-shards/de03-official-announcement-recovery-20261214.json').read_bytes())=='9ad15667531aa11250d190b4e239fcaee4db429043c7c29dbe24b61348cffb6b'
assert sha((ROOT/'content/official-announcement-classification-review.json').read_bytes())=='fe7bfbc659bfeb123cb31c77f41e12e5882bc999c24c4cbf0c17953d266a67d3'
assert sha((ROOT/'content/announcement-previous-renderings.json').read_bytes())=='8d9c5333017c4bbc0e919dcf576a707784610f223b836c1ca86f5d7be395ca70'
prefix=(ROOT/'templates/page-prefix.tpl').read_text(encoding='utf-8');suffix=(ROOT/'templates/page-suffix.tpl').read_text(encoding='utf-8')
languages={'ko':('', '독일 법령'),'en':('en/','German legislation'),'zh':('zh/','德国法规'),'es':('es/','Legislación alemana'),'de':('de/','Deutsche Gesetze')}
def page(title,canonical,lang,body):
    head=prefix.replace('__TITLE__',escape(title)).replace('__CANONICAL__',escape(canonical,quote=True)).replace('__LANG__',lang)
    return head+'<main>'+body+'</main>'+suffix
pending={}
for d in documents:
    assert d['documentLanguage']=='de' and d['repository']=='world-law-de-03' and d['canonicalUrl']==BASE+d['localPath']
    body=load(ROOT/'content/bodies'/(d['id']+'.json'))['html'].encode('utf-8');assert sha(body)==d['structuredRendering']['htmlSha256']
    details={'Source':d['sourcePage'],'Edition':d['revisionIdentifier'],'XML build date':d['sourceBuildDate'],'Retrieved':d['retrievedAt'],'Ausfertigung (execution, not commencement)':d['originalExecutionDate'],'Commencement':'Not independently resolved','Edition status':'Official-portal non-authentic consolidation; current/historical legal force not independently certified','Source XML SHA-256':d['sourceSha256'],'Retained text SHA-256':d['textSha256']}
    if d.get('originalExecutionDateRaw')=='0000-00-00':details['Ausfertigung (execution, not commencement)']='Not supplied; source placeholder0000-00-00, not a real date'
    if d.get('parentSourceRelationship'):
        relation=d['parentSourceRelationship'];details['Parent source / adoption']=relation['sourcePage'];details['Current official related section']=relation['currentOfficialSectionUrl'];details['Parent relationship limits']=relation['notice']
    if d.get('renderingRevision'):
        revision=d['renderingRevision'];details['Processing revision']=('Reviewed official-announcement rendering v3; not a legal amendment' if revision['renderer']=='de-xml-text-structure-v3-official-announcement' else 'Corrected text-only rendering v2; not a legal amendment');details['Unchanged official source edition']=d['originalSourceRevisionIdentifier'];details['Earlier rendering']=revision['previousCanonicalUrl'];details['Processing corrected at (not a legal date)']=revision['processingCorrectedAt']
    metadata='<dl>'+''.join('<dt>'+escape(k)+'</dt><dd>'+('<a href="'+escape(v,quote=True)+'">Official source</a>' if k in ['Source','Parent source / adoption','Current official related section','Earlier rendering'] else escape(v))+'</dd>' for k,v in details.items())+'</dl>'
    article='<article lang="de" class="law-document"><p class="kind">'+escape(d['kind'])+'</p><h1>'+escape(d['title'])+'</h1><p class="scope">'+escape(d['versionLabel'])+'</p>'+metadata+body.decode('utf-8')+'</article>'
    footer='<footer><p>Partial unofficial text reproduction. Figures, tables, formulas, external files and source editorial notes are omitted at their source positions. Consult the full official source before relying on the text.</p><p class="attribution">Source: Gesetze im Internet (BMJV / BfJ). XML transformed into text by NaNa Law Library. Legislative wording: <a href="'+d['rightsUrl']+'">UrhG §5(1)</a>. Referenced private standards remain subject to §5(3). <a href="https://www.gesetze-im-internet.de/hinweise.html">Official edition and reuse guidance</a>. No government endorsement.</p><a href="'+BASE+'">German legislation</a> · <a href="https://nanalab.kr/world-law-portal/">World law portal</a></footer>'
    if d['kind']=='official-source-heading':
        footer='<footer><p>Factual official-source title, edition and citation metadata only. The source XML supplies no normative body. No unavailable tariff, implementing-provision or other underlying wording is reproduced, translated or reconstructed; underlying text rights, legal form and current force are not certified.</p><p class="attribution">Source: <a href="'+d['sourcePage']+'">Gesetze im Internet (BMJV / BfJ)</a>. Factual metadata transformed by NaNa Law Library. <a href="https://www.gesetze-im-internet.de/hinweise.html">Official source and processing guidance</a>. Editorial notes are excluded. No government endorsement.</p><a href="'+BASE+'">German source directory</a> · <a href="https://nanalab.kr/world-law-portal/">World law portal</a></footer>'
    if d.get('relatedOfficialSourceRecords'):
        assert d['retainedBodyDuplicateReview']['status']=='reviewed-same-wording-distinct-official-publication-records'
        links=''.join('<a href="'+escape(peer['canonicalUrl'],quote=True)+'">'+escape(peer['lawIdentifier']+' — '+', '.join(p['periodical']+' '+p['citation'] for p in peer['officialPublications']))+'</a>' for peer in d['relatedOfficialSourceRecords'])
        footer+='<aside class="related-official-publication"><p>'+escape(d['retainedBodyDuplicateReview']['notice'])+'</p>'+links+'</aside>'
    html=page(d['title'],d['canonicalUrl'],'de',article+footer)
    target=ROOT/d['localPath'];target.parent.mkdir(exist_ok=True)
    if target.exists() and target.read_bytes()!=html.encode('utf-8'):raise AssertionError('Existing immutable source page would change')
    pending[d['localPath']]=html
groups={}
for d in documents:groups.setdefault((d['lawIdentifier'],d['sourceSha256']),[]).append(d)
assert len(groups)==1558
preferred=[next((d for d in reversed(group) if d.get('renderingRevision')),group[0]) for group in groups.values()]
items=''
for group in groups.values():
    current=next((d for d in reversed(group) if d.get('renderingRevision')),group[0])
    archives=''.join('<a href="'+d['canonicalUrl']+'">Earlier rendering (before processing correction)</a>' for d in group if d['id']!=current['id'])
    items+='<li><div class="document"><a class="document-link" lang="de" href="'+current['canonicalUrl']+'">'+escape(current['title'])+'</a><p class="edition">'+escape(current['versionLabel'])+'</p>'+archives+'<a href="'+current['sourcePage']+'">Official source</a></div></li>'
navigation='<nav class="country-nav">'+''.join('<a href="'+BASE+path+'" lang="'+language+'">'+label+'</a>' for language,(path,label) in languages.items())+'</nav>'
for language,(path,label) in languages.items():
    body='<h1>'+label+'</h1>'+navigation+'<p class="scope">'+str(len(groups))+' official-source snapshots in German shard3. Earlier snapshots remain in their original repositories; no new legal amendments are asserted. Factual-only headings and source excerpts are labelled individually. Non-authentic official-portal consolidations; text only and partial reproduction. Actual edition build and retrieval dates retained. No national completeness or legal-force certification. Editorial notes, figures, tables, formulas and external files omitted with position notices.</p><p><a href="https://nanalab.kr/world-law-portal/">World law portal</a> · <a href="'+BASE+'sitemap.xml">Sitemap</a></p><section><h2>Deutschland · Germany</h2><ol>'+items+'</ol></section><footer>Source: <a href="https://www.gesetze-im-internet.de/">Gesetze im Internet</a>. Legislative wording under <a href="https://www.gesetze-im-internet.de/urhg/__5.html">UrhG §5(1)</a>; original source and processing notices retained on every document. Interface language does not change the original German wording.</footer>'
    pending[path+'index.html']=page(label,BASE+path,language,body)
for relative,html in pending.items():
    target=ROOT/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(html,encoding='utf-8',newline='\n')
save(ROOT/'additions-catalog.json',registry);save(ROOT/'document-manifest.json',registry)
urls=[BASE+path for path,_ in languages.values()]+[d['canonicalUrl'] for d in documents]
assert len(urls)==len(set(urls)) and len(urls)<=50000
xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(url)+'</loc></url>\n' for url in urls)+'</urlset>\n'
(ROOT/'sitemap.xml').write_text(xml,encoding='utf-8',newline='\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n',encoding='utf-8',newline='\n')
counts={'localSourceDocuments':len(groups),'localRenderingSnapshots':len(documents),'correctedRenderingSnapshots':3,'distinctOfficialLawIdentifiers':len({d['lawIdentifier'] for d in documents}),'localNormativeBodyDocuments':sum(not d.get('officialSourceExcerpt',False) for d in preferred),'sourceExcerptDocuments':sum(bool(d.get('officialSourceExcerpt')) for d in preferred),'factualHeadingDocuments':sum(d['kind']=='official-source-heading' for d in preferred),'localLawDocuments':len(documents),'localHtmlPages':len(pending),'localCanonicalPages':len(pending),'sitemapUrls':len(urls)}
publication={'schemaVersion':1,'repository':'world-law-de-03','publicBase':BASE,'counts':counts,'asOf':release['asOf'],'languages':list(languages),'languagePaths':{key:value[0] for key,value in languages.items()},'scope':'Selected official-portal non-authentic consolidated legislative wording. Original German text, partial reproduction; no completeness, current legal-force or indexing certification.','textOnly':True,'pdfsProvided':False,'imagesProvided':False,'machineTranslation':False,'allFourPublisherIntegrationsInEveryHTML':True,'localPreviewGuardBeforeIntegrations':True,'sharedBookBanner':'https://nanalab.kr/src_cdn/banner/astra.js','sourceInventoryEntriesAtObservation':release['officialInventoryEntries']}
for name in ['publication.json','publisher-status.json','collection-scope.json']:save(ROOT/name,publication)
save(ROOT/'site-manifest.json',{'repository':'world-law-de-03','pages':{name:sha(value.encode('utf-8')) for name,value in pending.items()},'counts':counts})
print(json.dumps({'builtHTML':len(pending),'lawDocuments':len(documents),'sitemapUrls':len(urls)}))
