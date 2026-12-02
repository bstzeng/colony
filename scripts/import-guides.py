"""Import reviewed local records, never infer a solution from color events."""
import json,sys,shutil,re,datetime,colorsys
from pathlib import Path
repo=Path(__file__).resolve().parents[1]; workspace=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else repo.parent
out=repo/'docs/data';out.mkdir(parents=True,exist_ok=True)
def load(p,default=None):
 return json.loads(p.read_text()) if p.exists() else default

def col(v):
 return int(re.search(r'\d+',str(v)).group()) if v is not None else None

def name(h):
 r,g,b=[int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)];hue,s,v=colorsys.rgb_to_hsv(r,g,b);hue*=360
 if s<.12:return '白色' if v>.83 else '灰色' if v>.43 else '深灰'
 if v<.4:return '黑紫' if b>g else '深色'
 if 35<hue<75:return '淡黃' if s<.5 else '黃色'
 if 75<=hue<160:return ('淡綠' if s<.35 else '萊姆綠' if hue<95 else '綠色') if v>.72 else '深綠'
 if 160<=hue<205:return '冰藍' if s<.35 else '青色'
 if 205<=hue<260:return '淡藍' if s<.35 else '藍紫'
 if 260<=hue<300:return '淡紫' if s<.35 else '紫色'
 if hue>=300 or hue<10:return '粉紅' if s<.45 else '洋紅' if hue>300 else '珊瑚紅' if v>.85 else '紅色'
 return '桃色' if s<.4 else '橘色' if v>.8 else '磚紅'

catalog=[]
for n in range(994,1301):
 local=workspace/f'colony{n}';p=local/'walkthrough.json'
 if not p.exists():p=repo/f'level-{n}'/'walkthrough.json'
 if not p.exists():continue
 raw=load(p);meta=raw.get('metadata',{});src=raw.get('source',{});status=load(local/'live-test-status.json',{});actions=load(local/'live-actions.json',[])
 passed=status.get('status') in ('victory','passed')
 palette={x.get('id',x.get('color_id')):x for x in raw.get('palette',[])}
 steps=[]
 for i,s in enumerate(raw['steps'],1):
  # Use the successfully executed order, with its original source step mapping.
  a=actions[i-1] if passed and len(actions)==len(raw['steps']) else {}
  cards=[]
  for c in a.get('cards',s['cards']):
   pal=palette.get(c.get('color_id'),{});hx=c.get('hex',c.get('palette_hex',c.get('sampled_hex',pal.get('hex'))))
   if not hx or not re.fullmatch(r'#[A-Fa-f0-9]{6}',hx):raise ValueError((n,i,c))
   cards.append({'column':col(c.get('original_column',s.get('original_column'))),'colorId':c.get('color_id'),'hex':hx,'name':c.get('color_name_zh') or pal.get('name_zh') or name(hx),'count':c['initial_count']})
  column=col(a.get('original_column',s.get('original_column',s.get('clicked_original_column'))));t=s.get('video_time_s',s.get('arrival_video_s',s.get('slot_arrival_time_s',0)))
  steps.append({'step':i,'column':column,'cards':cards,'linked':len(cards)>1,'videoTime':t,'sourceStep':a.get('source_step',s.get('source_step',i)),'wait':s.get('simple_wait',f'先確認 {len(cards)} 個空格。' if len(cards)>1 else '有空格再點。'),'detail':s.get('next_step_wait_condition',s.get('wait_condition',s.get('note',''))),'liveWait':a.get('observed_wait_reason',''),'note':s.get('notes',s.get('note',''))})
 source=raw.get('source_url',meta.get('source_url',src.get('url','')))
 item={'level':n,'status':'tested' if passed else 'video','source':source,'channel':raw.get('source_channel',raw.get('channel',meta.get('channel',src.get('channel','')))),'published':raw.get('published_at_taipei',raw.get('published_at_client_timezone',meta.get('publish_date_taipei',src.get('publish_time_utc8','')))),'version':raw.get('source_version',meta.get('game_version_visible',src.get('visible_game_version',''))),'board':raw.get('board_description',meta.get('board','')),'initialColumns':raw.get('initial_columns'),'clicks':len(steps),'cards':sum(len(x['cards'])for x in steps),'attempts':status.get('attempts_started'),'elapsed':status.get('first_input_to_victory_observation_s'),'notes':raw.get('notes',[]),'palette':list(palette.values()),'steps':steps,'rawGuide':raw,'liveActions':actions if passed else []}
 # Only the public source opening is shown; no phone/account screenshots or videos are uploaded.
 image=local/'source-initial.jpg'
 if image.exists():
  (repo/'docs/images').mkdir(exist_ok=True);shutil.copy2(image,repo/f'docs/images/{n}.jpg');item['image']=f'images/{n}.jpg'
 (out/f'{n}.json').write_text(json.dumps(item,ensure_ascii=False,indent=2)+'\n')
 catalog.append({k:item.get(k) for k in ['level','status','clicks','cards','elapsed','image']})
(out/'index.json').write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'target':1300,'levels':catalog},ensure_ascii=False,indent=2)+'\n')
print(f'Imported {len(catalog)} guides, {catalog[0]["level"]}–{catalog[-1]["level"]}')
