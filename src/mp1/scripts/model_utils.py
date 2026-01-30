import torch
import numpy as np
import cv2
from simple_enet import SimpleENet

# 1. DO NOT CHANGE ANY FUNCTION HEADERS
# 2. YOU MUST FILL OUT BOTH FUNCTIONS


def load_model() -> SimpleENet:
    # load your best model
    ##### YOUR CODE STARTS HERE #####

    model = None

    ##### YOUR CODE ENDS HERE #####
    return model

def inference(model: SimpleENet, image: np.ndarray, device: str) -> np.ndarray:
    """
    The main image processing pipeline for your model
    
    :param model: pytorch model
    :type model: SimpleENet
    :param image: a BGR image taken from the GEM's camera
    :type image: np.ndarray
    :param device: the device on which the model should run on ("cpu" or "cuda")
    :type device: str
    :return: binary lane-segmented image
    :rtype: ndarray
    """
    ##### YOUR CODE STARTS HERE #####

    mask = None
    
    ##### YOUR CODE ENDS HERE #####
    return mask


