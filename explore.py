import nibabel as nib
import numpy as np

#load file
#/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/BraTS20_Training_001_flair.nii
flair_path = '/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/BraTS20_Training_001_flair.nii'
seg_path ='/Users/farahjabeen/Desktop/BRATS_PROJECT/brats20-dataset-training-validation/BraTS2020_TrainingData/MICCAI_BraTS2020_TrainingData/BraTS20_Training_001/BraTS20_Training_001_seg.nii'

img = nib.load(flair_path)
data = img.get_fdata()

seg_path = nib.load(seg_path)
seg_data = seg_path.get_fdata()

print('Shape:', data.shape)
print('Data type:', data.dtype)
print('Min value:', np.min(data))
print('Max value:', np.max(data))   
print('Height:', data.shape[0])
print('Width:', data.shape[1])
print('Number of slices:', data.shape[2])
print('Segmentation shape:', seg_data.shape) 