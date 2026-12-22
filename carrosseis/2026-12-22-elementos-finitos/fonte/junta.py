import numpy as np,glob,cv2,sys
for q in('capa','parede','fim'):
    f=glob.glob(f'p_{q}_*.npy')
    if not f: continue
    a=np.mean([np.minimum(np.load(x)[:,:,:3],6) for x in f],0); s=np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055); s=(np.clip(s,0,1)*255).astype(np.uint8)
    cv2.imwrite(f'foto_{q}.jpg',cv2.fastNlMeansDenoisingColored(s[:,:,::-1],None,4,7,5,15),[1,93]); print(q,len(f))
