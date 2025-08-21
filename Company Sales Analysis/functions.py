import numpy as np
import os

def load_data():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "sales_data.txt")
    try:
        data = np.loadtxt(file_path,delimiter=',', skiprows=1, usecols=range(1,7),dtype=np.float64)
        regions = np.loadtxt(file_path, delimiter=',', skiprows=1,usecols=0, dtype=str)
#months
        with open(file_path, 'r', encoding='utf-8') as f:
          
            header_line = f.readline()
           
            months_list = header_line.strip().split(',')
            
           
            months = months_list[1:]
            
        return data, regions, np.array(months)
    except FileNotFoundError:
        return None, None, None
    except ValueError:
        return None, None, None
    
def clean_data(loaded_data): 
    if loaded_data is None: 
        return None
    
    sales_data = np.copy(loaded_data)
    boolean_data = np.isnan(sales_data)

    for i in range(sales_data.shape[0]):
        mean = np.nanmean(sales_data[i])
        sales_data[i] = np.where(boolean_data[i], mean, sales_data[i])

    return sales_data




    
def mean_sale_of_region(sales_data): 
    if sales_data is None:
        return None
    mean_sale = np.mean(sales_data, axis=1)
    return mean_sale.reshape(-1,1)


def conditional_sales(data):

    
    condition = (data > 300) | (data < 200)
    raw_ind, col_ind = np.where(condition)
    return raw_ind, col_ind

    

    
def main():
    numerical_data, regions, months = load_data()
    sales_data = clean_data(numerical_data)
    if sales_data is not None and regions is not None and months is not None:  
        mean_sales = mean_sale_of_region(sales_data)
        for i in range(mean_sales.shape[0]):
            print(f'Mean sales of region   {regions[i]}   is {mean_sales[i].item():.2f} USD.')
        
        max_sale = np.max(sales_data)
        min_sale = np.min(sales_data)
        print(f' \nMaximum and minimum sales are corresponding {max_sale} USD and {min_sale} USD.')

        raw_ind, col_ind = conditional_sales(sales_data)
        # 2. ინდექსების მასივების გამოყენებით ერთიანად ამოვარჩევთ ყველა საჭირო ელემენტს
        selected_regions = regions[raw_ind]
        selected_months = months[col_ind]
        selected_sales = sales_data[raw_ind, col_ind]

        print("\n--- Sales Highlights (> 300 or < 200) ---")
       
        formatted_sales = np.char.mod('%.2f', selected_sales)
        output_array = np.stack((selected_regions, selected_months, formatted_sales), axis=1)

        
        for row in output_array:
            print(f"რეგიონი: {row[0]}, თვე: {row[1]}, გაყიდვები: {row[2]}")

        
    else:
        print(f"The data could not be loaded. Please check the file's existence or format.")

if __name__ == "__main__":
    main() 



        

