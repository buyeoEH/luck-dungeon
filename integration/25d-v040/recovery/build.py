from pathlib import Path
import re,sys
root=Path(__file__).parent
src=Path(sys.argv[1]); out=Path(sys.argv[2]); s=src.read_text()
def once(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b,1)
once('LUCK Dungeon v0.3.19 본판 이미지·효과음 · Isolated Web Playtest','LUCK Dungeon 2.5D 복원판 · 0.4.0-recovery.1')
s=s.replace('"version": "0.3.19-main-media.1"','"version": "0.4.0-recovery.1"')
s=s.replace('"build_id": "0319-0d067d1e25547553"','"build_id": "25d-recovery-040-1"')
once('n=Math.max(1,Math.floor(count)),width=Math.min(live.length,n)','n=1+Math.max(0,Math.floor(count)),width=Math.min(live.length,n)')
s=s.replace('총 수치만큼 100%·70%·50%… 타격','기본 100% 타격 후 수치만큼 70%·50%… 추가 타격')
s=s.replace('카드 100%·70%·50%…','기본 100% + 카드 70%·50%…')
# Isolated preview: avoid submitting reconstruction test runs to the live database.
s=re.sub(r'window\.LUCK_CLOUD_CONFIG\s*=\s*\{[^}]*\};','window.LUCK_CLOUD_CONFIG = {};',s,count=1)
# Record timing for all events at the existing emission point; preserve event schema.
once('phase:context.phase||phase,...p','phase:context.phase||phase,client_time:new Date().toISOString(),elapsed_ms:currentPlayMs(),...p')
s=s.replace('score:scoreValue()});roundUses=[];','score:scoreValue(),run_luck:typeof trialState313!=="undefined"?trialState313.runLuck:null,link_gauge:typeof p1Round!=="undefined"?p1Round.gaugeBonus:null});roundUses=[];')
module_root=root if (root/'luck040-ui.css').exists() else root.parent
css=(module_root/'luck040-ui.css').read_text()+'\n'+(root/'restore.css').read_text();js=(module_root/'luck040-ui-core.js').read_text()+'\n'+(root/'restore.js').read_text()
once('</head>','<style>'+css+'</style></head>');once('</body>','<script>'+js+'</script></body>');out.write_text(s);print(out,out.stat().st_size)
