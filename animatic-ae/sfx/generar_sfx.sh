#!/bin/sh
# Genera los dos efectos que el storyboard sintetiza en el navegador (Web Audio):
#   tambor.wav  golpe grave del final A (seno 95→42 Hz con caída de 1,6 s + chasquido)
#   pluma.wav   raspado de pluma del final B (7 roces de ruido filtrado)
# Uso: sh animatic-ae/sfx/generar_sfx.sh
cd "$(dirname "$0")"
T=0.6126
ffmpeg -y -loglevel error -f lavfi -i "aevalsrc='0.9*sin(2*PI*95*$T*(1-exp(-t/$T)))*exp(-t*4.2)+if(lt(t,0.25),0.35*(random(0)*2-1)*pow(1-t/0.25,4),0)':s=48000:d=1.7" \
  -af "lowpass=f=1800,volume=1.4" -ac 2 tambor.wav
ffmpeg -y -loglevel error -f lavfi -i "aevalsrc='(random(0)*2-1)*(between(t,0,0.13)*sin(PI*t/0.13)+between(t,0.17,0.31)*sin(PI*(t-0.17)/0.14)+between(t,0.36,0.47)*sin(PI*(t-0.36)/0.11)+between(t,0.52,0.67)*sin(PI*(t-0.52)/0.15)+between(t,0.70,0.80)*sin(PI*(t-0.70)/0.10)+between(t,0.86,1.00)*sin(PI*(t-0.86)/0.14)+between(t,1.03,1.15)*sin(PI*(t-1.03)/0.12))':s=48000:d=1.3" \
  -af "bandpass=f=3800:width_type=q:w=1.2,volume=2.5" -ac 2 pluma.wav
echo "✓ tambor.wav y pluma.wav"
