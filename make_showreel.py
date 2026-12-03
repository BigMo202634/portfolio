"""Render the 60-second portfolio cut from BIG MO's local source exports.

The paths below describe the edit used for the published MP4. They are source
paths on the creator's workstation, not dependencies of the static website.
"""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
output = root / 'dist' / 'big-mo-showreel-60s.mp4'
tmp = root.parent / 'work' / 'showreel_render'
tmp.mkdir(parents=True, exist_ok=True)
downloads = Path(r'C:\Users\user\Downloads')
clips = [
    ('Commercial story', downloads/'BOSS_story_15s.mp4', 0, 7),
    ('Property campaign', downloads/'claude saves'/'vertica_flow'/'vertica_reel_v8.mp4', 2, 7),
    ('AI property film', downloads/'bigmo_v5_claude_listing_photos.mp4', 16, 7),
    ('Aerial cinematography', downloads/'YEMSAYS'/'village drone'/'DJI_20261127142106_0109_D.MP4', 5, 7),
    ('Location storytelling', downloads/'EFS_ISFY5_convener_broll_v3.mp4', 86, 7),
    ('AI product content', downloads/'bigmo_v3_perfume_ad_v3.mp4', 1, 7),
    ('AI marketing edit', downloads/'claude saves'/'BIG MO Video 4'/'bigmo_v4_5part_prompt_final.mp4', 9, 7),
    ('Commercial story', downloads/'BOSS_story_15s.mp4', 8, 7),
]

def ffmpeg(*args):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)

title_font = 'C\\:/Windows/Fonts/arial.ttf'
def slate(file, lines, duration):
    filters = ['format=yuv420p']
    for text,y,size,color in lines:
        filters.append(f"drawtext=fontfile='{title_font}':text='{text}':fontsize={size}:fontcolor={color}:x=(w-text_w)/2:y={y}")
    ffmpeg('-f','lavfi','-i','color=c=0x111310:s=720x1280:r=24','-t',duration,
           '-vf',','.join(filters),'-an','-c:v','libx264','-preset','veryfast','-crf',23,
           '-pix_fmt','yuv420p',file)

parts=[]
intro=tmp/'00-intro.mp4'
slate(intro,[('BIG MO',500,78,'0xf1f0e9'),('FILM / EDIT / AI',608,25,'0xd4e49a')],2)
parts.append(intro)
for n,(section,path,start,duration) in enumerate(clips,1):
    target=tmp/f'{n:02d}-{section.lower().replace(" ","-")}.mp4'
    # Vertical films retain their composition; the aerial is center cropped.
    vf='scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=24,format=yuv420p,setsar=1'
    ffmpeg('-ss',start,'-t',duration,'-i',path,'-vf',vf,'-an',
           '-c:v','libx264','-preset','veryfast','-crf',25,'-pix_fmt','yuv420p',target)
    parts.append(target)
outro=tmp/'09-outro.mp4'
slate(outro,[('BIG MO',470,80,'0xf1f0e9'),('IDEAS DESERVE TO MOVE PEOPLE.',585,28,'0xd4e49a'),('bigmo202634.github.io/portfolio',650,18,'0xbfc5b9')],2)
parts.append(outro)

playlist=tmp/'concat.txt'
playlist.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts),encoding='utf-8')
joined=tmp/'joined.mp4'
ffmpeg('-f','concat','-safe',0,'-i',playlist,'-c','copy',joined)
music=downloads/'claude saves'/'promo-music.mp3'
ffmpeg('-i',joined,'-ss',0,'-t',60,'-i',music,
       '-filter_complex','[1:a]volume=0.7,afade=t=in:st=0:d=1.5,afade=t=out:st=57:d=3[a]',
       '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k',
       '-t',60,'-movflags','+faststart',output)
print(output, output.stat().st_size)
