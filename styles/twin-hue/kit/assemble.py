"""Encode a loop per move, the joined film with music, the key frames and the reference frames."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import subprocess,os,shutil,json
from PIL import Image
R=ROOT+"/"; FIN=R+"fin/"; O=R+"analysis/"; os.makedirs(O,exist_ok=True); FPS=25
LEN=dict(A=75,B=80,C=84,D=68,F=80,E=80,G=100); S={}; n=0      # frames per scene after the trims in comp.py
for k,v in LEN.items(): S[k]=n; n+=v
TOTAL=n; LIFT=34.88; SNAP=(S["B"]+round(1.10*FPS))/FPS        # the beat comes in at LIFT in the track; put it on the snap back
MUSIC=os.environ.get("TH_MUSIC",R+"sounds/music.ogg")
def ff(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
def gain():
    """one fixed gain, so the quiet start stays quiet: -15 LUFS, or lower if the peak would pass -1.5 dB"""
    e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-t",str(TOTAL/FPS),"-i",MUSIC,"-af",f"afade=t=in:d=0.25,afade=t=out:st={TOTAL/FPS-1.5}:d=1.5,loudnorm=print_format=json","-vn","-f","null","-"],capture_output=True,text=True).stderr
    j=json.loads(e[e.rindex("{"):]); return round(min(-15-float(j["input_i"]),-1.7-float(j["input_tp"])),2)
def loop(name,a,b,poster):
    ff("-framerate",FPS,"-start_number",a,"-i",FIN+"%04d.jpg","-frames:v",b-a,"-vf","scale=960:540:flags=lanczos","-c:v","libx264","-crf",22,"-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart","-an",O+name+".mp4")
    Image.open(FIN+"%04d.jpg"%poster).resize((960,540),Image.LANCZOS).save(O+name+".jpg",quality=88)
if __name__=="__main__":
    loop("rail",S["A"],S["B"],S["A"]+50); loop("dusk",S["B"],S["C"],S["B"]+62); loop("pair",S["C"],S["D"],S["C"]+50)
    loop("turn",S["D"],S["F"],S["D"]+36); loop("name",S["F"],S["E"],S["F"]+52); loop("dive",S["E"],S["G"],S["E"]+58); loop("close",S["G"],TOTAL,S["G"]+75)
    D=TOTAL/FPS
    ff("-framerate",FPS,"-i",FIN+"%04d.jpg","-i",MUSIC,"-t",D,"-af",f"afade=t=in:d=0.25,afade=t=out:st={D-1.5}:d=1.5,volume={gain()}dB,aresample=48000","-c:v","libx264","-crf",21,"-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",O+"hero.mp4")
    for i,(s,k) in enumerate((("A",50),("B",62),("C",50),("D",36),("E",52),("G",75))): Image.open(FIN+"%04d.jpg"%(S[s]+k)).save(O+"kf-%02d.jpg"%(i+1),quality=88)
    shutil.copy(O+"kf-01.jpg",O+"hero.jpg"); Image.open(FIN+"0000.jpg").save(O+"hero.jpg",quality=88)
    os.makedirs(R+"ref",exist_ok=True)
    for i,(s,k) in enumerate((("B",28),("B",36),("C",4),("E",31),("E",72),("F",50))): shutil.copy(FIN+"%04d.jpg"%(S[s]+k),R+"ref/%02d.jpg"%(i+1))
    print(TOTAL,D,"music from",LIFT-SNAP)
