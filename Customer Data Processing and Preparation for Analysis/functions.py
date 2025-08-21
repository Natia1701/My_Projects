import numpy as np
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "customer_data.txt")

def create_file():
    customer_data = """CustomerID,Age,Income,SpendScore
1,35,50000,75
2,28,80000,90
3,NaN,45000,60
4,50,NaN,30
5,32,65000,85
6,40,70000,NaN
7,25,NaN,95"""
    try:
        with open (file_path, "w") as file:
            file.write(customer_data)
        return file_path
    except IOError:
        print(f'file did not create.')
        return None
    

def load_data(file):
    if file is None:
        print ("Data loading failed because the file could not be created.")
        return None
    
    

    try:
        data = np.loadtxt(file_path, delimiter=',', skiprows=1, usecols=range(1,4))
        return data
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
        return None
    
def cleaned_data(data):
    if data is None:
        return None
    
    copied_data = np.copy(data)

    # fill ages column
    copied_data[:,0] = np.where(np.isnan(copied_data[:,0]), np.roll(copied_data[:,0], -1), copied_data[:,0])
    
    #fill incomes column
    
    mean_income = np.nanmean(copied_data[:,1])
    copied_data[:,1] = np.where(np.isnan(copied_data[:,1]), mean_income, copied_data[:,1])

    #fill SpendScores column
    mean_spendscore = np.nanmean(copied_data[:,2])
    copied_data[:,2] = np.where(np.isnan(copied_data[:,2]), mean_spendscore, copied_data[:,2])


    return copied_data

def conditon_spend(data):
    if data is None:
        return None
    copied_data = np.copy(data)
    boolean_column = np.where(copied_data[:,2] >  70, 1, 0)
    copied_data = np.hstack((copied_data, boolean_column.reshape(-1,1)))
    return copied_data

def statistic(data):
    if data is None:
        return None
    mean_age = np.mean(data[:,0])
    mean_income = np.mean(data[:,1])
    max_spendscore = np.max(data[:,2])
    min_spendscore = np.min(data[:,2])
    return mean_age, mean_income, max_spendscore, min_spendscore




    

