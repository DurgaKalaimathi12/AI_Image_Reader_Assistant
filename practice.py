import torch
import matplotlib.pyplot as plt

i = torch.tensor(1)
print (i)
j = torch.tensor([1,2,3,4,5])
print (j)
print (j.shape)
m = torch.tensor([1.2, 3.5, 5.1, 6])
print (m)
print (m.dtype)
k = torch.tensor([[1,2,3],
                  [4,5,6]])
print (k)
print (k.shape)

image = torch.rand([100,100,3])
print (image.shape)
plt.imshow(image)
plt.show()

if (torch.cuda.is_available()):
    device = torch.device("cuda")
else:
    device = torch.device ("cpu")
k = k.to(device) # tensor device
print (device)

#Automatic Gradient Calculation
sample =  torch.tensor(5.0, requires_grad = True)
test = sample * sample
test.backward()
print (sample.grad)

# Activation functions -> Loss function, AutoGrad, Optimizer, ReLU, Sigmoid, Softmax
# Neural network -> Weights and biases
# Forward/ Backward propagation
# CNN -> Convolutional Neural network for Image processing [easyOCR available now to read txt from image]