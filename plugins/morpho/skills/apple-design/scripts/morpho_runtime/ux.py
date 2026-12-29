"""Validation and transactional persistence of scoped UX documents."""
from __future__ import annotations
import json
import re
from pathlib import Path
from .registry import REGISTRY_REL_PATH, default_registry, load_registry, register_artifact, mark_consumers_stale, sha256_bytes, sha256_file
from .transaction import commit_writes, _make_finding
from .contracts import project_path

DOCUMENTS = {'brief.md':'ux-brief', 'journeys.md':'ux-journey', 'information-architecture.md':'ux-ia', 'flows.md':'ux-flow', 'content-and-feedback.md':'ux-content', 'research-plan.md':'ux-study-plan', 'research-synthesis.md':'ux-synthesis', 'acceptance.md':'ux-acceptance'}

def validate_ux_contract(contract: dict) -> list:
    errors = []
    def fail(message): errors.append(_make_finding(len(errors)+1, 'D32', 'docs/morpho/ux', 'valid UX contract', message, 'Correct the contract and retry.'))
    if not isinstance(contract, dict):
        fail('contract must be an object'); return errors
    required = {'schemaVersion','workId','revision','mode','scope','sourceRecords','claims','tasks','flows','acceptanceCriteria','dependencyIds'}
    if set(contract) != required: fail('missing or unexpected contract fields')
    if not isinstance(contract.get('schemaVersion'),str) or not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?',contract['schemaVersion']): fail('invalid schemaVersion')
    if not isinstance(contract.get('workId'),str) or not re.fullmatch(r'[a-z][a-z0-9-]*',contract['workId']): fail('invalid workId')
    if type(contract.get('revision')) is not int or contract['revision'] < 1: fail('revision must be positive')
    if contract.get('mode') not in ('define','create','update','research-plan','research-synthesis'): fail('invalid mode')
    if not isinstance(contract.get('scope'),str) or not contract['scope'].strip(): fail('scope is required')
    for key in ('sourceRecords','claims','tasks','flows','acceptanceCriteria','dependencyIds'):
        if not isinstance(contract.get(key),list): fail(key+' must be an array')
    if errors: return errors
    ids = set()
    for record in contract['sourceRecords']:
        if not isinstance(record,dict) or set(record) != {'id','kind','location'} or any(not isinstance(record.get(k),str) or not record[k].strip() for k in ('id','kind','location')): fail('invalid source record'); continue
        if not re.fullmatch(r'[a-z][a-z0-9-]*:[a-z0-9][a-z0-9-]*', record['id']): fail('invalid source record id')
        if record['id'] in ids: fail('duplicate source record id')
        ids.add(record['id'])
    claim_ids = set()
    for claim in contract['claims']:
        if not isinstance(claim,dict) or set(claim) != {'id','text','classification','evidenceIds'} or claim.get('classification') not in ('observed','supplied','assumed','proposed') or not isinstance(claim.get('id'),str) or not claim['id'] or not isinstance(claim.get('text'),str) or not claim['text'] or not isinstance(claim.get('evidenceIds'),list): fail('invalid claim'); continue
        if claim['id'] in claim_ids: fail('duplicate claim id')
        claim_ids.add(claim['id'])
        evidence = claim['evidenceIds']
        if any(not isinstance(x,str) or x not in ids for x in evidence) or claim['classification'] in ('observed','supplied') and not evidence: fail('claim evidence must resolve to source records')
    if any(not isinstance(x,str) or not re.fullmatch(r'[a-z][a-z0-9-]*:[a-z0-9][a-z0-9-]*',x) for x in contract['dependencyIds']): fail('invalid dependency ID')
    for collection in ('tasks', 'flows'):
        for item in contract[collection]:
            if not isinstance(item, dict) or not isinstance(item.get('id'), str) or not item['id']:
                fail('invalid ' + collection + ' item')
    task_ids = {x['id'] for x in contract['tasks'] if isinstance(x, dict) and isinstance(x.get('id'), str)}
    for item in contract['acceptanceCriteria']:
        fields={'id','taskId','condition','expectedBehavior','verificationMethod','evidenceIds','status'}
        if not isinstance(item,dict) or set(item)!=fields or any(not isinstance(item.get(k),str) or not item[k] for k in ('id','taskId','condition','expectedBehavior')) or item.get('verificationMethod') not in ('static','browser','manual','native') or item.get('status') not in ('passed','failed','unverified','not-applicable') or not isinstance(item.get('evidenceIds'),list) or any(not isinstance(x,str) or x not in ids for x in item['evidenceIds']) or item.get('taskId') not in task_ids: fail('invalid acceptance criterion')
    return errors

def write_ux_work(workdir: Path, contract: dict, documents: dict[str,str]) -> dict:
    findings=validate_ux_contract(contract)
    if not isinstance(documents,dict) or not documents or any(k not in DOCUMENTS or not isinstance(v,str) or not v.strip() for k,v in documents.items()): findings.append(_make_finding(99,'D32','docs/morpho/ux','allowed nonempty markdown documents','invalid document map','Supply only supported document names.'))
    def blocked(findings): return {'status':'blocked','changedPaths':[],'findings':findings,'checks':[],'affectedConsumers':[],'unresolved':[f['id'] for f in findings]}
    if findings: return blocked(findings)
    try:
        regpath=project_path(workdir,REGISTRY_REL_PATH)
        snapshots={REGISTRY_REL_PATH: sha256_file(regpath) if regpath.is_file() else None}
        registry=load_registry(workdir) if regpath.exists() else default_registry()
        base='docs/morpho/ux/'+contract['workId']+'/'
        old_contract=project_path(workdir,base+'contract.json')
        snapshots[base+'contract.json']=sha256_file(old_contract) if old_contract.is_file() else None
        contract_id='ux-contract:'+contract['workId']
        owned_contract=registry['artifacts'].get(contract_id)
        if old_contract.exists():
            if owned_contract is None or owned_contract.get('path') != base+'contract.json' or owned_contract.get('sha256') != snapshots[base+'contract.json']:
                raise ValueError('unowned or modified UX contract')
            old=json.loads(old_contract.read_text(encoding='utf-8'))
            if contract['revision'] != old['revision']+1: raise ValueError('revision must increment by one')
        elif owned_contract is not None: raise ValueError('registered UX contract is missing')
        elif contract['revision'] != 1: raise ValueError('initial revision must be one')
        payloads={base+name:text.encode('utf-8') for name,text in documents.items()}
        payloads[base+'contract.json']=(json.dumps(contract,indent=2)+'\n').encode()
        registry=register_artifact(registry,{'id':contract_id,'kind':'ux-contract','path':base+'contract.json','sha256':sha256_bytes(payloads[base+'contract.json']),'environment':None,'layers':[],'dependencies':[],'systemRevision':None,'verification':'unverified'})
        changed=set()
        for name,kind in DOCUMENTS.items():
            if name not in documents: continue
            path=base+name; data=payloads[path]; aid=kind+':'+contract['workId']
            existing=registry['artifacts'].get(aid)
            if existing is not None and existing['path'] != path:
                raise ValueError('registered UX artifact path differs: ' + aid)
            dest = project_path(workdir, path)
            snapshots[path]=sha256_file(dest) if dest.is_file() else None
            if dest.exists() and (existing is None or existing['sha256'] != snapshots[path]):
                raise ValueError('unowned or modified UX document: ' + path)
            if existing is None or existing['sha256'] != sha256_bytes(data): changed.add(aid)
            registry=register_artifact(registry,{'id':aid,'kind':kind,'path':path,'sha256':sha256_bytes(data),'environment':None,'layers':[],'dependencies':contract['dependencyIds'],'systemRevision':None,'verification':'unverified'})
        registry,affected=mark_consumers_stale(registry,changed)
        payloads[REGISTRY_REL_PATH]=(json.dumps(registry,indent=2)+'\n').encode()
        writes=[]
        for path,data in payloads.items():
            writes.append({'path':path,'content':data,'expectedSha256':snapshots[path],'ownerMarkers':None,'expectedAbsent':snapshots[path] is None})
        result=commit_writes(workdir,writes)
        if result['status']=='applied': result['affectedConsumers']=affected
        return result
    except (ValueError, OSError, KeyError, TypeError) as exc:
        return blocked([_make_finding(1,'D32','docs/morpho/ux','valid registry and work revision',str(exc),'Correct the input and retry.')])
