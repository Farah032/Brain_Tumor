import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np


base = '/Users/farahjabeen/Desktop/BRATS_PROJECT/BRATS_DATA/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/'

t1 = nib.load(base + 'BraTS20_Training_001_t1.nii').get_fdata()
t2 = nib.load( base + 'BraTS20_Training_001_t2.nii').get_fdata()

flair = nib.load(base + 'BraTS20_Training_001_flair.nii').get_fdata()
seg = nib.load(base + 'BraTS20_Training_001_seg.nii').get_fdata()


print("T1 shape:", t1.shape)
print("T2 shape:", t2.shape)
print("Flair shape:", flair.shape)
print('Seg unique values:', np.unique(seg))

mid_slice = t1.shape[2] // 2

fig, axes = plt.subplots(1, 4, figsize=(20, 5))
axes[0].imshow(t1[:, :, mid_slice], cmap='gray'); axes[0].set_title('T1')
axes[1].imshow(t2[:, :, mid_slice], cmap='gray'); axes[1].set_title('T2')
axes[2].imshow(flair[:, :, mid_slice], cmap='gray'); axes[2].set_title('Flair')
axes[3].imshow(seg[:, :, mid_slice], cmap='gray'); axes[3].set_title('Segmentation')
for ax in axes:    ax.axis('off')
plt.savefig('brats_first_look.png', dpi=100)
plt.show()
print('Shape of one MRI volume', t1.shape)
