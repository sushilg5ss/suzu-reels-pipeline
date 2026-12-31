"""usage: python3 kisan/tools/voice.py EP_DIR STATUS.json   (STATUS.json = creative_get_flow_run_status saved with _save_result_to_file)
Downloads vo.mp3 and writes words.json. Speech up to about 650 characters comes back with word timings, no paid transcript needed."""
import sys,json,subprocess
ep=sys.argv[1].rstrip('/');s=open(sys.argv[2]).read();d=json.loads(s[s.index('{'):])
m=[x for x in d.get('media',[]) if x.get('kind')=='audio'][-1]
subprocess.run(['curl','-sfL',m['url'],'-o',ep+'/vo.mp3'],check=True)
w=m.get('words') or next((t['words'] for t in d.get('transcripts',[]) if t.get('words')),None)
if not w:sys.exit('audio saved, but no word timings: run creative_transcribe_audio on this node, then call this again with the new status')
json.dump({'words':w},open(ep+'/words.json','w'),ensure_ascii=False);print('voice',m['duration_secs'],'s,',len(w),'words')
