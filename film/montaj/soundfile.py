import numpy as np
from scipy.io import wavfile
def read(y):
    h,w=wavfile.read(y);return (w.astype(float)/{'int16':32768,'int32':2147483648}.get(str(w.dtype),1)),h
def write(y,x,h): wavfile.write(y,h,(np.clip(x,-1,1)*32767).astype(np.int16))
