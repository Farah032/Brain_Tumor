import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np

base_path = '/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/'
#/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001
#load 4 modalities
#/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/BraTS20_Training_001_flair.nii
flair = nib.load(base_path+'BraTS20_Training_001_flair.nii').get_fdata()
t1 = nib.load(base_path+'BraTS20_Training_001_t1.nii').get_fdata()
t1ce = nib.load(base_path+'BraTS20_Training_001_t1ce.nii').get_fdata()
t2 = nib.load(base_path+'BraTS20_Training_001_t2.nii').get_fdata()

#pick slice 80 middle of brain-tumor visible here
slice_idx =80

fig, axes = plt.subplots(1,4,figsize =(16,4))
axes[0].imshow(flair[:,:,slice_idx], cmap = 'gray')
axes[0].set_title('FLAIR')
axes[1].imshow(t1[:,:,slice_idx], cmap = 'gray')
axes[1].set_title('T1')
axes[2].imshow(t1ce[:,:,slice_idx], cmap = 'gray')
axes[2].set_title('T1CE')
axes[3].imshow(t2[:,:,slice_idx], cmap = 'gray')
axes[3].set_title('T2')

for ax in axes:
    ax.axis('off')

plt.suptitle('BraTS20_Training_001 - Slice 80', fontsize = 14)
plt.tight_layout()
plt.savefig('brats20_training_001_slice80.png')
plt.show()
print('Figure saved')