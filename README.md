---
dataset_info:
  features:
  - name: image
    dtype: image
  - name: label
    dtype:
      class_label:
        names:
          '0': anthracnose
          '1': bacterial spot
          '2': downy mildew
          '3': healthy
          '4': pest damage
  splits:
  - name: train
    num_bytes: 1438062855
    num_examples: 17291
  download_size: 1438727744
  dataset_size: 1438062855
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
license: cc-by-4.0
task_categories:
- image-classification
size_categories:
- 10K<n<100K
tags:
- agml
- agriculture
- observation-level-leaf
---
# Spinach Classification

RGB images of Spinach captured with a handheld camera, labelled with one class per image. The dataset contains 17,291 images across 5 classes: anthracnose, bacterial spot, downy mildew, healthy, pest damage.

This dataset is indexed on https://project-agml.github.io/ as part of the AgML python library.

## Source

- Dataset: https://data.mendeley.com/datasets/ymtzd8cf6x/1

**Level of observation:** leaf

The dataset itself can be cited as:

Kulkarni, Pradnya Vishram; Gohokar, Vinaya (2026), “Spinach Dataset”, Mendeley Data, V1, doi: 10.17632/ymtzd8cf6x.1


*This dataset was reformatted from its original format to match HuggingFace standards.*
