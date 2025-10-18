import numpy as np
# np.insert(array,index,value,axis=none)
# arr = np.array([10,20,30,40,50,60])
# new_arr = np.insert(arr,2,100)
# print(new_arr)

arr_2d = np.array([[1,2],[3,4]])
print(arr_2d)
new_arr_2d = np.insert(arr_2d,1,[10,11],axis=0)
print(new_arr_2d)