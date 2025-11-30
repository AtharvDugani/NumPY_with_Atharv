import numpy as np

# array = np.arange(11)
# print("Basic slicing: ",array[2 : 8])
# print("slicing with step: ",array[2 : 8 : 2])
# print("slicing with negative step: ",array[-1])

# array = np.array([[1,2,3],
#                   [4,5,6],
#                   [7,8,9]])
# print("Specific slicing: ",array[0,1])
# print("Entire row: ",array[1])
# print("Entire coloumn: ", array[:, 1])

# --------------------------------------------------------------------------------------------------------------------

# array = np.array([4,7,8,5,9,6,1,2,3])
# print("Sorted array: ",np.sort(array))

# array_2D = np.array([[4,1,2],
#                      [8,6,1],
#                      [7,8,6]])
# print("sorting 2D array by coloumn:\n",np.sort(array_2D, axis=0))
# print("sorting 2D array by Rows:\n",np.sort(array_2D, axis=1))


# --------------------------------------------------------------------------------------------------------------------


# Filtering
# numbers = np.arange(1,11)
# print("Array: ",numbers)

# even_no = numbers[numbers % 2 ==0]
# print("Even number from array: ",even_no)

# mask = numbers % 2 != 0 # mask is noting but a container that hold the entire expression 
# print("Odd numbers from array: ",numbers[mask])

# indices = [0, 4, 3]
# print("List as indices: ",numbers[indices]) # We can give list as indices

# where_result = np.where(numbers>5)
# # print(where_result) #This will gives the indices
# print("Where clause: ",numbers[where_result])

# conditoinal_array = np.where(numbers > 5, numbers * numbers, numbers) # where(condition, if true, else/array)
# print("Conditional Array: ",conditoinal_array )


# --------------------------------------------------------------------------------------------------------------------


# Concatinating array
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])

# combine = np.concatenate((arr1, arr2))
# print("Concatination of array:",combine)


# compatibality of array
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])
# arr3 = np.array([4,5,6])

# print("Compatibility Shapes: ",arr1.shape == arr2.shape)

# --------------------------------------------------------------------------------------------------------------------


# Adding and removing data
# Original = np.array([[1,2,3],
#                      [4,5,6]])
# print("Original array:\n",Original)

# new_row = np.array([7,8,9])
# with_new_row = np.vstack((Original, new_row))
# print("New row added:\n",with_new_row)

# new_col = np.array([[11],
#                     [12],
#                     [13]])
# with_new_col = np.hstack((with_new_row, new_col))
# print("New coloumn added:\n",with_new_col)


# --------------------------------------------------------------------------------------------------------------------

# Aritmetic operatoins on vectors and matrices
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])

# print("Addition of two vectors:",arr1 + arr2)
# print("Substraction of two vectors:",arr2 - arr1)

# arr1 = np.array([[1,2],
#                   [3,4],
#                   [5,6]])

# arr2 = np.array([[1,2,3],
#                 [4,5,6]])


# print("Multiplicatoin of two matrices:\n",np.dot(arr1, arr2))