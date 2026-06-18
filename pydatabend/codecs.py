import subprocess


def h261(input_file):
    cmd = rf'''
ffmpeg -i "{input_file}" \
-vf "scale=352:288,setdar=3/2" \
-c:v h261 \
-b:v 1000k \
-g 900 \
-c:a mp2 \
-b:a 64k \
-ar 16000 \
-af "volume=40dB" \
output.avi

cp output.avi glitch.avi

for OFF in $(seq 200000 10000 3000000); do
  head -c 200 /dev/urandom | \
  dd of=glitch.avi bs=1 seek=$OFF conv=notrunc 2>/dev/null
done
'''
    subprocess.run(cmd, shell=True)


def h263(input_file):
    cmd = rf'''
ffmpeg -i "{input_file}" \
-vf "scale=352:288,setdar=3/2" \
-c:v h263 \
-b:v 1000k \
-g 900 \
-c:a mp2 \
-b:a 64k \
-ar 16000 \
-af "volume=40dB" \
output.avi

cp output.avi glitch.avi

for OFF in $(seq 200000 10000 3000000); do
  head -c 200 /dev/urandom | \
  dd of=glitch.avi bs=1 seek=$OFF conv=notrunc 2>/dev/null
done
'''

    subprocess.run(cmd, shell=True)


def sorenson_h263(input_file):
    cmd = rf'''
ffmpeg -i "{input_file}" \
-vf "scale=352:288,setdar=3/2" \
-c:v flv \
-b:v 1000k \
-g 900 \
-c:a mp2 \
-b:a 64k \
-ar 16000 \
-af "volume=40dB" \
output.avi

cp output.avi glitch.avi

for OFF in $(seq 200000 10000 3000000); do
  head -c 200 /dev/urandom | \
  dd of=glitch.avi bs=1 seek=$OFF conv=notrunc 2>/dev/null
done
'''

    subprocess.run(cmd, shell=True)
