import sherpa_onnx as s,soundfile as sf,glob,os,sys
from scipy.signal import resample_poly
d=os.path.expanduser('~/w/dl/asr/');g=lambda p:sorted(glob.glob(d+p))[0]
r=s.OfflineRecognizer.from_transducer(encoder=g('encoder*'),decoder=g('decoder*'),joiner=g('joiner*'),tokens=d+'tokens.txt',num_threads=4)
for f in sys.argv[1:]:
    x,sr=sf.read(f,dtype='float32'); x=x if x.ndim==1 else x.mean(1); x=resample_poly(x,1,3).astype('float32')
    st=r.create_stream(); st.accept_waveform(16000,x); r.decode_stream(st); print(os.path.basename(f),'=>',st.result.text)
