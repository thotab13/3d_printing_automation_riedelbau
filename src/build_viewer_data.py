#!/usr/bin/env python3
"""Stage 4 (optional): write viewer/data.js for the interactive plan viewer.
Skipped when the viewer's plan tiles are not present."""
import json
from collections import defaultdict
from paths import PROCESSED_JSON, VIEWER_DIR

def main():
    meta_file=VIEWER_DIR/'tiles'/'_meta.json'
    if not meta_file.exists():
        print('viewer/tiles/_meta.json not found - skipping viewer data'); return
    proc=json.load(open(PROCESSED_JSON,encoding='utf-8'))
    meta=json.load(open(meta_file,encoding='utf-8'))
    byplan=defaultdict(list)
    for o in proc['clean']:
        byplan[o['plan']].append({'id':o['opening_id'],'label':o['label'],'type':o['type'],
          'geom':o['geometry'],'l':o['length_cm'],'w':o['width_cm'],'h':o['height_cm'],
          'wt':o['weight_kg'],'x':o['x_pt'],'y':o['y_pt'],'dup':bool(o.get('is_duplicate')),'np':o.get('n_plans',1)})
    plans=[{'name':n,'img':'tiles/'+n+'.png','w':meta[n]['w'],'h':meta[n]['h'],'openings':byplan.get(n,[])} for n in sorted(meta)]
    payload={'plans':plans,'master_count':len(proc['master']),'raw_count':len(proc['clean']),
             'slab_count':sum(1 for m in proc['master'] if m['type']=='Ceiling'),
             'wall_count':sum(1 for m in proc['master'] if m['type']=='Wall')}
    with open(VIEWER_DIR/'data.js','w',encoding='utf-8') as f:
        f.write('window.OPENING_DATA='+json.dumps(payload)+';')
    print('wrote viewer/data.js')

if __name__=='__main__':
    main()
