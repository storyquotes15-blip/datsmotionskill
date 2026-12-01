#!/usr/bin/env python3
"""Mix a voiceover over the backsound: voice cleanup, music ducking under speech,
loudness to -14 LUFS (social media), peak limit, then mux onto the video.

Whole voiceover at a fixed offset (use this when the video was warped to the voice):
  python3 mix.py --vo voice.wav --vo-offset 0.9 --music music.wav --duration 99.8 \
                 --video out/video.mp4 --out out/final.mp4

Voiceover cut into phrases and placed per scene (when the video is NOT warped):
  python3 mix.py --vo voice.wav --plan plan.json --music music.wav --duration 93.5 ...
  plan.json = [[src_start, src_end, target_start, tempo], ...]   tempo 1.0 = unchanged

Other options: --music-gain 1.0, --duck-ratio 3.5, --wav-only (write out/final_mix.wav only)
"""
import argparse, json, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('--vo', required=True); ap.add_argument('--music', required=True)
ap.add_argument('--duration', type=float, required=True)
ap.add_argument('--vo-offset', type=float, default=0.0); ap.add_argument('--plan')
ap.add_argument('--music-gain', type=float, default=1.0); ap.add_argument('--duck-ratio', type=float, default=3.5)
ap.add_argument('--video'); ap.add_argument('--out', required=True); ap.add_argument('--wav-only', action='store_true')
a = ap.parse_args()

clean = 'aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2'
fc = []
if a.plan:
    P = json.load(open(a.plan))
    fc.append(f'[0:a]{clean},asplit={len(P)}' + ''.join(f'[v{i}]' for i in range(len(P))))
    for i, (s, e, tgt, k) in enumerate(P):
        tempo = f',atempo={k}' if k != 1 else ''
        fc.append(f'[v{i}]atrim={s}:{e},asetpts=PTS-STARTPTS{tempo},afade=t=in:d=0.03,'
                  f'afade=t=out:st={max(0, (e - s) / k - 0.06):.3f}:d=0.06,adelay={int(tgt * 1000)}:all=1[p{i}]')
    fc.append(''.join(f'[p{i}]' for i in range(len(P))) + f'amix=inputs={len(P)}:normalize=0[vraw]')
else:
    fc.append(f'[0:a]{clean},adelay={int(a.vo_offset * 1000)}:all=1[vraw]')
fc.append(f'[vraw]apad=whole_dur={a.duration},atrim=0:{a.duration},pan=stereo|c0=c0|c1=c0,asplit=2[vo][vosc]')
fc.append(f'[1:a]aresample=48000,volume={a.music_gain}[mus]')
fc.append(f'[mus][vosc]sidechaincompress=threshold=0.035:ratio={a.duck_ratio}:attack=30:release=450:makeup=1[duck]')
fc.append('[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=false[out]')
wav = a.out.rsplit('.', 1)[0] + '_mix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.vo, '-i', a.music, '-filter_complex', ';'.join(fc),
                '-map', '[out]', '-ar', '48000', '-c:a', 'pcm_s16le', wav], check=True)
if a.wav_only or not a.video:
    print('wrote', wav); sys.exit()
tmp = a.out + '.tmp.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', tmp], check=True)
import os; os.replace(tmp, a.out); print('wrote', a.out)
