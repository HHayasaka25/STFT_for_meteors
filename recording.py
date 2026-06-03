"""
指定した長さに区切って音声を録音する。

requirement:
    pip install SoundCard
    pip install SoundFile
"""

import soundcard as sc
import soundfile as sf
import datetime

# マイク一覧を出力
mics = sc.all_microphones()
print("-----------------------\n")
print(type(mics))
print(mics)

# デフォルトのマイクを出力
default_mic = sc.default_microphone()
print("-----------------------\n")
print(type(default_mic))
print(default_mic)

# ============
#   録音・保存
# ============
fs = 2500       # サンプリング周波数 [Hz]
sec_per_rec = 5 # 録音1回の長さ [s]

i=0

with default_mic.recorder(samplerate=fs) as mic:
    while True:
        i = i+1
        # 現在時刻の取得
        t_delta = datetime.timedelta(hours=9)
        print(t_delta)
        JST = datetime.timezone(t_delta, 'JST')
        now = datetime.datetime.now(JST)
        d = now.strftime('%Y%m%d%H%M%S')
        # 録音
        print("Recording...")
        data = mic.record(numframes=fs*sec_per_rec)
        #保存
        print("Saving...")
        sf.write(f'./wavfiles./{i:05}_{d}.wav', data, fs)
        print(f'Complete {i:05}_{d}\n')


"""
参考サイト
- プログラム：https://qiita.com/3998/items/fe7bf6f0a3be20cafdd8  
- マイク一覧の取得：https://note.com/nagisa_hoshimori/n/nca6dcd21c23f
"""