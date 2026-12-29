import re
s=open('/root/w/src/tts2.py').read()
s=re.sub(r"L=\[.*?\)\]","L=[('t1','Ủa!... Còn sớm mà.',1.08),('n2','Tèo... sống chậm thiệt.',1.0)]",s,flags=re.S).replace("range(8)","range(24)").replace("want=re.sub(r'[^\\w ]','',t.lower())","want={'t1':'ủa còn sớm mà','n2':'tèo sống chậm thiệt'}[i]").replace("(1.3,1.5,1.7)","(1.25,1.45)")
exec(s)
