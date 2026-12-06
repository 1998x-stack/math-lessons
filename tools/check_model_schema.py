from pathlib import Path
import json
from jsonschema import Draft202012Validator
r=Path(__file__).resolve().parents[1]
for folder,schema in [('models','model.schema.json'),('model-cases','model-case.schema.json')]:
 validator=Draft202012Validator(json.loads((r/'schemas'/schema).read_text(encoding='utf-8')))
 for p in sorted((r/'data'/folder).glob('*.json')):
  validator.validate(json.loads(p.read_text(encoding='utf-8')))
print('Model and source-case schemas passed')
