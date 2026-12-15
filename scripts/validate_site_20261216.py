"""Validate every generated route and independently reproject the private official XML."""
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from html.parser import HTMLParser
from collections import Counter
import hashlib,json,re,sys,xml.etree.ElementTree as ET
from source_projection import render,verify_projection,xml_tree
from source_projection_v2 import render as render_v2,verify_projection as verify_v2
ROOT=Path(__file__).resolve().parents[1];BASE='https://nanalab.kr/world-law-de-03/'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
documents=load(ROOT/'content/documents.json')['documents'];assert documents
assert load(ROOT/'additions-catalog.json')['documents']==load(ROOT/'document-manifest.json')['documents']==documents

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
pages=list(ROOT.rglob('*.html'));assert len(pages)==len(documents)+5
ids=set();versions=set();texts=set();canonical=set();links=0
landing_html=[(ROOT/(prefix+'index.html')).read_text(encoding='utf-8') for prefix in ['','en/','zh/','es/','de/']]
manifest=load(ROOT/'site-manifest.json');assert len(manifest['pages'])==len(pages)
for page in pages:
    relative=page.relative_to(ROOT).as_posix();raw=page.read_bytes();html=raw.decode('utf-8');assert sha(raw)==manifest['pages'][relative]
    expected=BASE+(relative.removesuffix('index.html') if relative.endswith('index.html') else relative)
    assert re.findall(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"',html)==[expected]
    assert expected not in canonical;canonical.add(expected)
    for tag in ['adsense','gtm','ga4-loader','ga4-config','gtm-noscript','cloudflare-fallback']:
        assert html.count('data-nana-publisher="'+tag+'"')==1,(relative,tag)
    for token in ['GTM-NV2WWQXB','G-2ZYSF0173P','ca-pub-9767176956440077','9f3423bb0d034d91bbe1a12afeff2429','https://nanalab.kr/src_cdn/banner/astra.js','https://nanalab.kr/apps/']:
        assert token in html,(relative,token)
    guard=html.index('data-nana-local-guard');assert guard<html.index('https://nanalab.kr/src_cdn/banner/astra.js') and guard<html.index('data-nana-publisher="adsense"')
    assert all(value in html[:html.index('data-nana-publisher="adsense"')] for value in ['localhost','127','file:','Content-Security-Policy','connect-src'])
    assert not re.search(r'<(?:img|svg|picture|table|math|object|embed|video|audio|canvas)\b',html,re.I)
    assert not re.search(r'<meta[^>]+name="(?:robots|googlebot)"[^>]+content="[^"]*noindex',html,re.I)
    assert '\ufffd' not in html
    for article in re.findall(r'<article\b[^>]*>(.*?)</article>',html,re.S):
        assert not re.search(r'<script\b|\son[a-z]+\s*=|(?:href|src)="(?:javascript|data):',article,re.I)
    for href in re.findall(r'(?:href|src)="([^"]+)"',html):
        u=urlsplit(urljoin(expected,href.replace('&amp;','&')))
        if u.netloc=='nanalab.kr' and u.path.startswith('/world-law-de-03/'):
            path=unquote(u.path[len('/world-law-de-03/'):]);path+='index.html' if not path or path.endswith('/') else ''
            assert (ROOT/path).is_file(),(relative,path);links+=1
assert links>=len(documents)*5,'All five directory-to-law link sets must be checked against the actual shard paths'
byid={d['id']:d for d in documents}
for d in documents:
    if d.get('renderingRevision'):
        revision=d['renderingRevision']
        if revision['renderer']=='de-xml-text-structure-v3-official-announcement':
            previous=next(x for x in load(ROOT/'content/announcement-previous-renderings.json')['documents'] if x['id']==revision['previousDocumentId'])
            assert revision['reviewSha256']=='fe7bfbc659bfeb123cb31c77f41e12e5882bc999c24c4cbf0c17953d266a67d3'
            assert d['officialAnnouncementReview'] in load(ROOT/'content/official-announcement-classification-review.json')['documents']
            assert d['officialAnnouncementReview']['id']==previous['id'] and not d['officialSourceExcerpt']
            assert d['retainedStatutoryBodySha256']==d['officialAnnouncementReview']['textSha256']
            assert d['structuredRendering']['reviewedOfficialAnnouncementNodes']==1 and d['omissions']==[]
        else:
            previous=byid[revision['previousDocumentId']]
            assert revision['reviewSha256']=='e135d1f72a5d5e3dc82a8a04919e23cd310c3763aa03155cd664cdb23d813ba8'
        for field in ['lawIdentifier','sourceSlug','sourceSha256','archiveSha256','sourcePage','sourceData','retrievedAt','originalExecutionDate','sourceBuildDate','rights','rightsUrl']:assert d[field]==previous[field]
        assert d['editionIntent']=='rendering-correction' and not revision['newLegalAmendment'] and d['originalSourceRevisionIdentifier']==previous['revisionIdentifier']
        assert d['structuredRendering']['sourceTreeSha256']==previous['structuredRendering']['sourceTreeSha256'] and d['structuredRendering']['sourceLeafSequenceSha256']==previous['structuredRendering']['sourceLeafSequenceSha256']
    assert d['id'] not in ids;ids.add(d['id'])
    version=(d['lawIdentifier'],d['revisionIdentifier']);assert version not in versions;versions.add(version)
    assert d['textSha256'] not in texts;texts.add(d['textSha256'])
    assert d['country']=='DE' and d['documentLanguage']=='de' and d['kind'] in ['act','ordinance','official-notice','official-decree','ordinance-annex','statutory-bylaw','official-procedural-rule','official-procedural-annex','official-source-heading','official-state-agreement','official-award-statute']
    assert d['canonicalUrl']==BASE+d['localPath'] and d['localPath']=='world-laws/'+d['id']+'.html'
    assert d['sourcePage']=='https://www.gesetze-im-internet.de/'+d['sourceSlug']+'/'
    assert d['sourceData']==d['sourcePage']+'xml.zip'
    assert d['effectiveDate'] is None and not d['authoritativePromulgatedOriginal']
    if d['sourceSlug']=='wrv':
        assert d['id']=='de-gii-wrv-20120625152447-6f8b832a021a' and d['sourceSha256']=='6f8b832a021a8f92cd6e0c12561ae60529a6ab1e047644d9f1d8ed0206150acd' and d['originalExecutionDate']=='1919-08-11'
        assert d['historicalEditionStatus']=='historical-enactment-portal-excerpts; present application independently unresolved' and d['sourcePartialNormativeScope']=='Historical1919constitutional enactment:the official portal supplies only Article109with explicit omitted paragraphs and Articles136,137,138,139,141. This is not a full historical Weimar Constitution or a certification of present legal force. No missing provisions reconstructed.'
        assert d['sourcePartialNormativeScope'] in (ROOT/d['localPath']).read_text(encoding='utf-8')
    else:assert d['historicalEditionStatus']=='not-independently-resolved'
    assert d['sourceReuseReview']['sourceSha256']==d['sourceSha256']
    if d['kind']=='official-source-heading':
        assert d['sourceReuseReview']['policy']=='factual-bibliographic-data-only' and d['retainedStatutoryBodyNonWhitespaceCharacters']==0 and d['officialSourceExcerpt'] and d['underlyingFullTextPending']
        assert 'no normative body' in (ROOT/d['localPath']).read_text(encoding='utf-8')
    else:assert d['sourceReuseReview']['policy']=='UrhG-5-1'
    if d['kind'] in ['official-procedural-rule','official-procedural-annex']:assert d['sourceLawTypeReview']['evidence']
    if d['kind'] in ['ordinance-annex','statutory-bylaw','official-procedural-annex','official-award-statute','official-state-agreement']:
        assert d['sourceLawTypeReview']['evidence'] and d['parentSourceRelationship']['sourcePage'].startswith('https://www.gesetze-im-internet.de/')
        assert d['parentSourceRelationship']['notice'] in (ROOT/d['localPath']).read_text(encoding='utf-8')
    if d['kind']=='official-award-statute':assert len(d['sourceLawTypeReview']['evidence'])==3 and 'presidential' in d['sourceReuseReview']['basis']
    html=(ROOT/d['localPath']).read_text(encoding='utf-8');body=load(ROOT/'content/bodies'/(d['id']+'.json'))['html']
    assert html.count(body)==1 and html.count('<article ')==1 and sha(body.encode('utf-8'))==d['structuredRendering']['htmlSha256']
    for landing in landing_html:assert landing.count('href="'+d['canonicalUrl']+'"')==1
same_wording=[d for d in documents if d.get('relatedOfficialSourceRecords')]
assert len(same_wording)==2 and {d['id'] for d in same_wording}=={'de-gii-wzg-35abs4bek-1987-05-21-20120625145817-da9d32996ce5', 'de-gii-wzg-35abs4bek-1987-07-28-20120625150359-83bb06626e91'}
assert all(d['retainedBodyDuplicateReview']['sameCompleteSourceText'] is False and d['retainedBodyDuplicateReview']['differentOmittedCountryScopes'] is True for d in same_wording)
for d in same_wording:
    assert d['retainedBodyDuplicateReview']['newLegalAmendment'] is False and d['retainedBodyDuplicateReview']['distinctNewWording'] is False
    peers=d['relatedOfficialSourceRecords'];assert len(peers)==1
    peer=byid[peers[0]['id']];assert peer['id']!=d['id'] and peer['lawIdentifier']!=d['lawIdentifier']
    assert peer['retainedStatutoryBodySha256']==d['retainedStatutoryBodySha256']==d['retainedBodyDuplicateReview']['sha256']
    assert {peer['originalExecutionDate'],d['originalExecutionDate']}=={'1987-05-21','1987-07-28'} and peer['sourceSha256']!=d['sourceSha256']
    assert peers[0]['officialPublications']!=d['sourceLawTypeReview']['officialPromulgationReferences']
    html=(ROOT/d['localPath']).read_text(encoding='utf-8');assert 'class="related-official-publication"' in html and ('href="'+peer['canonicalUrl']+'"') in html and d['retainedBodyDuplicateReview']['notice'] in html
locations=[x.text for x in ET.parse(ROOT/'sitemap.xml').findall('{*}url/{*}loc')]
assert len(locations)==len(set(locations))<=50000 and set(locations)==canonical
assert 'User-agent: *\nAllow: /' in (ROOT/'robots.txt').read_text(encoding='utf-8')
private=0;leaves=0;omissions=0
if len(sys.argv) in [2,3]:
    task=Path(sys.argv[1]).resolve();receipts=load(task/'source-receipts.json');review=load(task/'source-review.json')
    assert review['passed'] and review['allReviewedCandidateMaterialReuseApproved'] and len(review['documents'])==55 and len(documents)==1559
    originals={r['slug']:r for r in receipts['documents']}
    reviewed={d['id']:{k:v for k,v in d.items() if k!='fragmentFile'} for d in review['documents']}
    selected=[d for d in documents if d['id'] in reviewed]
    assert len(selected)==len(originals)==len(reviewed)==55 and all(d==reviewed[d['id']] for d in selected),'Every new public record must exactly match the reviewed source plan'
    for d in selected:
        r=originals[d['sourceSlug']];raw=(task/'sources'/d['sourceSlug']/r['xml']['file']).read_bytes();assert sha(raw)==d['sourceSha256']==r['xml']['sha256']
        assert d['retrievedAt']==r['retrievedAt'] and sha((task/'sources'/d['sourceSlug']/r['zip']['file']).read_bytes())==d['archiveSha256']
        source=ET.fromstring(raw);tree=xml_tree(source);body=load(ROOT/'content/bodies'/(d['id']+'.json'))['html']
        if d.get('semanticLayoutReview'):generated,text,structure,excluded=render_v2(tree,d['sourcePage'],d['semanticLayoutReview']);proof=verify_v2(tree,body,d['semanticLayoutReview'])
        else:generated,text,structure,excluded=render(tree,d['sourcePage']);proof=verify_projection(tree,body)
        assert generated==body and structure==d['structuredRendering'] and excluded==d['omissions'] and proof==d['projection']
        assert d['title']==''.join(source.find('norm/metadaten/langue').itertext()) and d['sourceBuildDate']==source.attrib['builddate']
        assert (d.get('originalExecutionDateRaw') or d['originalExecutionDate'])==source.findtext('norm/metadaten/ausfertigung-datum')
        leaves+=proof['retainedLeaves'];omissions+=proof['outermostOmissions'];private+=1
    # A text mutation and source-attribute mutation must each fail independent projection.
    d=next(x for x in selected if x.get('semanticLayoutReview'));raw=(task/'sources'/d['sourceSlug']/'source.xml').read_bytes();tree=xml_tree(ET.fromstring(raw));fragment=load(ROOT/'content/bodies'/(d['id']+'.json'))['html']
    mutated,n=re.subn(r'(<span data-dl="\d+">)',r'\1CORRUPTED',fragment,count=1);assert n==1
    try:verify_v2(tree,mutated,d['semanticLayoutReview'])
    except AssertionError:pass
    else:raise AssertionError('Corrupt statutory text accepted')
    mutated=fragment.replace('data-da="','data-da="CORRUPTED',1)
    try:verify_v2(tree,mutated,d['semanticLayoutReview'])
    except (AssertionError,json.JSONDecodeError):pass
    else:raise AssertionError('Corrupt source attributes accepted')
result={'passed':True,'documents':len(documents),'htmlPages':len(pages),'sitemapUrls':len(locations),'internalLinksChecked':links,'privateSourcesRechecked':private,'retainedLeaves':leaves,'omittedSubtrees':omissions,'allFourPublisherTagsAndNoscript':True,'localGuardBeforeNetworkScripts':True,'corruptTextAndAttributesRejected':bool(private),'nationalCompletenessCertified':False,'legalForceCertified':False}
if len(sys.argv) in [2,3]:
    evidence=Path(sys.argv[2]).resolve() if len(sys.argv)==3 else Path(sys.argv[1]).resolve()
    assert not evidence.is_relative_to(ROOT) and '.tools' in evidence.parts,'Keep private validation evidence outside the public repository'
    (evidence/'source-check.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result))
