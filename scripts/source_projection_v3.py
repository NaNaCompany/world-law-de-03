"""Explicitly reviewed source-position exclusions; v1 remains untouched for archived HTML."""
from collections import Counter
from source_projection import EXCLUDE,INLINE,Projection,escape,sha,js,xml_tree
VERSION='de-xml-text-structure-v3-official-announcement'
APPROVED={'fd0eddf9d78f554707f17c80c21a2fd7a43c5945bfc2e7c00f50622b566189b7': {'id': 'de-gii-fzulbvinkrbek-20200824213004-fd0eddf9d78f', 'sourceSlug': 'fzulbvinkrbek', 'sourceSha256': 'fd0eddf9d78f554707f17c80c21a2fd7a43c5945bfc2e7c00f50622b566189b7', 'sourceTreeSha256': '07b720fc0b65e653d6f32e8bf42f44dfa00a8463e3132ce07c05310a118c264b', 'sourcePosition': '/dokumente/children/0/children/1/children/0/children/0/children/0/children/0', 'sourceXPath': '/dokumente/norm[1]/textdaten[1]/text[1]/Content[1]/P[1]/noindex[1]', 'subtreeSha256': '6750bad22a30ad590d2a2be094a32e095accc9099f965115a7674897152eb692', 'textSha256': '030c8ac34558dc50eb893e47a2308586d579f08af3985f64ff0b07d9fbe40614', 'tag': 'noindex', 'decision': 'retain-reviewed-official-announcement', 'officialHTMLURL': 'https://www.gesetze-im-internet.de/fzulbvinkrbek/BJNR195400020.html', 'officialHTMLSha256': 'e43a63807efe23fd938b0992528886ac3d79f2c46e4d0b1287023004f2ba3853', 'ownOfficialPromulgation': [{'type': 'amtlich', 'periodical': 'BGBl I', 'citation': '2020, 1954'}], 'rightsURL': 'https://www.gesetze-im-internet.de/urhg/__5.html', 'rightsHTMLSha256': '0d1230ebb389ebdfdd0cb265ac74ee91345d19787520507c4db51cf85e375524', 'reuseBasis': 'UrhG section5(1), exact own officially promulgated governmental announcement wording, not source editorial commentary or a referenced private work. XML noindex is a source markup element, not a public HTML robots instruction.', 'classificationReason': 'Own promulgated notice title/citation and operative governmental announcement. Exact wording is independently supplied in the official notice HTML. Only this source/hash/tree/position/subtree/text tuple is approved; all other source annotations remain excluded.', 'newLegalAmendment': False, 'currentLegalForceCertified': False}, 'ba8ca4cb13c60529f4d0b1e2f9d0a00e3faefb977f1fb1a01ec5926b16ecce01': {'id': 'de-gii-hochseeschginkrbek-20261022215511-ba8ca4cb13c6', 'sourceSlug': 'hochseeschginkrbek', 'sourceSha256': 'ba8ca4cb13c60529f4d0b1e2f9d0a00e3faefb977f1fb1a01ec5926b16ecce01', 'sourceTreeSha256': '1d2d3db28825cdfca840d11e0bf502220d346744b0e6f17603f4ddf513ae2cb1', 'sourcePosition': '/dokumente/children/0/children/1/children/0/children/0/children/0/children/0', 'sourceXPath': '/dokumente/norm[1]/textdaten[1]/text[1]/Content[1]/P[1]/noindex[1]', 'subtreeSha256': 'c60ee0e410a933ffa2f707332299fbab3f649747105c04c1d888b1e7c2779552', 'textSha256': 'fedf00088a7582cadedf6a3737597bc962e33d6a65123a71abd66420090062e3', 'tag': 'noindex', 'decision': 'retain-reviewed-official-announcement', 'officialHTMLURL': 'https://www.gesetze-im-internet.de/hochseeschginkrbek/BJNR13B0A0026.html', 'officialHTMLSha256': '7adb92b4e6785c7ba14dfdbf62b275f59500aeb6fa904609393cc4db9a9158ac', 'ownOfficialPromulgation': [{'type': 'amtlich', 'periodical': 'BGBl. I', 'citation': '2026, Nr. 315'}], 'rightsURL': 'https://www.gesetze-im-internet.de/urhg/__5.html', 'rightsHTMLSha256': '0d1230ebb389ebdfdd0cb265ac74ee91345d19787520507c4db51cf85e375524', 'reuseBasis': 'UrhG section5(1), exact own officially promulgated governmental announcement wording, not source editorial commentary or a referenced private work. XML noindex is a source markup element, not a public HTML robots instruction.', 'classificationReason': 'Own promulgated notice title/citation and operative governmental announcement. Exact wording is independently supplied in the official notice HTML. Only this source/hash/tree/position/subtree/text tuple is approved; all other source annotations remain excluded.', 'newLegalAmendment': False, 'currentLegalForceCertified': False}, '6a77fc43b6a24afb87086ad4526e8638a0070dbb503c91a12a9ab7b29437654b': {'id': 'de-gii-stvgart9s1inkrbek-20261022215512-6a77fc43b6a2', 'sourceSlug': 'stvgart9s1inkrbek', 'sourceSha256': '6a77fc43b6a24afb87086ad4526e8638a0070dbb503c91a12a9ab7b29437654b', 'sourceTreeSha256': '6264d584f50d8cfb0de0ed7c198bbf7e24d955e8de9adbe1d6edaadeea10beb9', 'sourcePosition': '/dokumente/children/0/children/1/children/0/children/0/children/0/children/0', 'sourceXPath': '/dokumente/norm[1]/textdaten[1]/text[1]/Content[1]/P[1]/noindex[1]', 'subtreeSha256': '7db0ec1166ed68ee164396dbd732048dafd08046f87ed95cb3184118428a0315', 'textSha256': '6149cde53fbcf64b8ffcf23f6b7624e6836b4d19fc0fab67054f48621f5766a4', 'tag': 'noindex', 'decision': 'retain-reviewed-official-announcement', 'officialHTMLURL': 'https://www.gesetze-im-internet.de/stvgart9s1inkrbek/BJNR13C0A0026.html', 'officialHTMLSha256': 'b4343157e0f80faf378ae496fe7ec53053bc08abd16966ffddd650ec56fb90d4', 'ownOfficialPromulgation': [{'type': 'amtlich', 'periodical': 'BGBl. I', 'citation': '2026, Nr. 316'}], 'rightsURL': 'https://www.gesetze-im-internet.de/urhg/__5.html', 'rightsHTMLSha256': '0d1230ebb389ebdfdd0cb265ac74ee91345d19787520507c4db51cf85e375524', 'reuseBasis': 'UrhG section5(1), exact own officially promulgated governmental announcement wording, not source editorial commentary or a referenced private work. XML noindex is a source markup element, not a public HTML robots instruction.', 'classificationReason': 'Own promulgated notice title/citation and operative governmental announcement. Exact wording is independently supplied in the official notice HTML. Only this source/hash/tree/position/subtree/text tuple is approved; all other source annotations remain excluded.', 'newLegalAmendment': False, 'currentLegalForceCertified': False}}
def bind_review(source,review):
    pin=APPROVED[review['sourceSha256']]
    assert review==pin and sha(js(source))==pin['sourceTreeSha256']
    node=source
    parts=pin['sourcePosition'].split('/')[2:]
    assert len(parts)%2==0
    for i in range(0,len(parts),2):
        assert parts[i]=='children';node=node['children'][int(parts[i+1])]
    assert node['tag']=='noindex' and node['attr']=={} and len(node['children'])==1 and isinstance(node['children'][0],str)
    assert sha(js(node))==pin['subtreeSha256'] and sha(node['children'][0])==pin['textSha256']
    def examine(n,path):
        if isinstance(n,str):return
        assert n['tag']!='pre','This narrowly scoped renderer has no approved pre-layout review'
        if n['tag']=='noindex':assert path==pin['sourcePosition'],'Unreviewed annotation encountered'
        for i,c in enumerate(n['children']):examine(c,path+'/children/'+str(i))
    examine(source,'/dokumente')
    return {}

def render(source,official,review):
    selected=bind_review(source,review);nodes=[];leaves=[];node_paths={};leaf_paths={};counts=Counter()
    def enumerate_tree(value,path):
        if isinstance(value,str):leaf_paths[path]=len(leaves);leaves.append(value);return
        assert set(value)<= {'tag','attr','children'};node_paths[path]=len(nodes);nodes.append(value);counts[value['tag']]+=1
        for i,child in enumerate(value['children']):enumerate_tree(child,path+'/children/'+str(i))
    enumerate_tree(source,'/dokumente');retained=[];omissions=[];seen=set()
    def make(value,path):
        if isinstance(value,str):
            index=leaf_paths[path];retained.append(index);return '<span data-dl="'+str(index)+'">'+escape(value)+'</span>'
        index=node_paths[path];tag=value['tag'];attributes=value['attr'];semantic=selected.get(path)
        if (tag in EXCLUDE and path!=review['sourcePosition']) or semantic:
            kind=semantic['decision'].removeprefix('omit-') if semantic else EXCLUDE[tag]
            detail=semantic['reason'] if semantic else 'Entire official '+tag+' subtree, including descendants. Adjacent titles and remarks outside the subtree remain.'
            omission={'type':kind,'position':path,'scope':detail,'notice':'Portal omission, not statutory wording: '+('preformatted '+kind if semantic else tag)+' omitted at this source position.','officialUrl':official,'sourceNode':index,'subtreeSha256':sha(js(value))}
            if semantic:
                seen.add(path);omission.update(semanticReview=True,sourceXPath=semantic['sourceXPath'],preTextSha256=semantic['preTextSha256'])
            omissions.append(omission)
            return '<aside class="de-omission" data-omitted-node="'+str(index)+'"><strong>Portal omission — '+escape('preformatted '+kind if semantic else tag)+'</strong><span class="de-source-path">'+escape(path)+'</span><span>'+escape(detail)+' This notice is not statutory text. </span><a href="'+escape(official,quote=True)+'">Official source</a></aside>'
        html_tag=INLINE.get(tag,'div');content=''.join(make(c,path+'/children/'+str(i)) for i,c in enumerate(value['children']));note=''
        if attributes:
            note='<small class="de-source-annotation"><span class="de-annotation-label">Source attributes (not statutory wording): </span>'+escape(js(attributes))+'</small>'
            if html_tag in ('span','ruby','rt','sup','sub'):note='<span class="de-source-annotation">Source attributes: '+escape(js(attributes))+'</span>'
        return '<'+html_tag+' data-dn="'+tag+':'+str(index)+'" data-da="'+escape(js(attributes),quote=True)+'">'+note+content+'</'+html_tag+'>'
    html='<div class="de-structured-source" data-de-renderer="'+VERSION+'">'+make(source,'/dokumente')+'</div>';assert seen==set(selected),'A reviewed semantic omission was hidden by a broader exclusion'
    text=''.join(leaves[i] for i in retained)
    structured={'renderer':VERSION,'htmlSha256':sha(html),'sourceLeafSequenceSha256':sha(js(leaves)),'retainedLeafSequenceSha256':sha(js([leaves[i] for i in retained])),'sourceTreeSha256':sha(js(source)),'textSha256':sha(text),'characters':len(text),'sourceLeafCount':len(leaves),'retainedLeafCount':len(retained),'sourceNodeCount':len(nodes),'structureCounts':dict(counts),'semanticOmittedNodes':len(selected),'reviewedOfficialAnnouncementNodes':1}
    return html,text,structured,omissions
def verify_projection(source,html,review):
    selected=bind_review(source,review);expected_nodes=[];expected_leaves=[];expected_omitted=[];ni=0;li=0
    def project(value,path,parent=None,excluded=False):
        nonlocal ni,li
        if isinstance(value,str):
            if not excluded:expected_leaves.append((li,parent,value))
            li+=1;return
        index=ni;ni+=1;this=value['tag']+':'+str(index);omit=(value['tag'] in EXCLUDE and path!=review['sourcePosition']) or path in selected
        if omit and not excluded:expected_omitted.append(index)
        if not excluded and not omit:expected_nodes.append((this,parent,value['attr']))
        for i,child in enumerate(value['children']):project(child,path+'/children/'+str(i),this,excluded or omit)
    project(source,'/dokumente');p=Projection();p.feed(html);p.close()
    assert not p.stack and p.capture is None
    assert p.nodes==expected_nodes,'Node order/parents/attributes differ'
    assert p.leaves==expected_leaves,'Retained source leaves/order/parents differ'
    assert p.omitted==expected_omitted,'Source-position omission partition differs'
    return {'retainedLeaves':len(expected_leaves),'retainedNodes':len(expected_nodes),'outermostOmissions':len(expected_omitted),'sourceLeaves':li,'sourceNodes':ni,'semanticOmittedNodes':len(selected),'reviewedOfficialAnnouncementNodes':1}
