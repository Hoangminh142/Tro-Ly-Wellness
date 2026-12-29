import warnings;warnings.filterwarnings('ignore')
import soundfile as sf, numpy as np, os, glob, difflib, re
from piper import PiperVoice, SynthesisConfig
from scipy.signal import resample_poly
from fractions import Fraction
import sherpa_onnx as s
h=os.path.expanduser('~/w/');V=PiperVoice.load(h+'dl/vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
g=lambda p:sorted(glob.glob(h+'dl/asr/'+p))[0]
R=s.OfflineRecognizer.from_transducer(encoder=g('encoder*'),decoder=g('decoder*'),joiner=g('joiner*'),tokens=h+'dl/asr/tokens.txt',num_threads=4)
def asr(x):
    st=R.create_stream();st.accept_waveform(16000,np.pad(resample_poly(x,1,3),4000).astype('float32'));R.decode_stream(st);return st.result.text.lower()
L=[('v1','Đỡ này!',.76),('t1','Ủa, còn sớm mà.',1.1),('n1','Người ta nói sống chậm lại.',1.0),('n2','Tèo sống chậm thiệt.',1.0),
('t2','Khát nước quá.',1.1),('n3','Đánh nhau thì cũng phải uống nước.',1.0),('v2','Đỡ này!',.76),('v3','Cây ở đâu ra vậy?',.76)]
for i,t,p in L:
    want=re.sub(r'[^\w ]','',t.lower());best=None
    for ls in (1.3,1.5,1.7):
      for k in range(8):
        x=np.concatenate([c.audio_float_array for c in V.synthesize(t,SynthesisConfig(length_scale=ls*p,noise_scale=.45+.03*k,noise_w_scale=.3+.07*k))])
        f=Fraction(1/p).limit_denominator(50);x=resample_poly(x,f.numerator,f.denominator)
        q=np.where(abs(x)>.02)[0];x=x[max(0,q[0]-500):q[-1]+1800];x=resample_poly(x/abs(x).max()*.9,320,147)
        o=asr(x);sc=difflib.SequenceMatcher(None,want.split(),o.split()).ratio()+.3*difflib.SequenceMatcher(None,want,o).ratio()
        if best is None or sc>best[0]+1e-6: best=(sc,x,o,ls)
    sf.write(h+f'a/{i}.wav',best[1],48000);print(i,t,'=>',best[2],round(best[0],2),best[3],round(len(best[1])/48000,2))
