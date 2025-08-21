import functions



def main():
    file = functions.create_file()
    data = functions.load_data(file)
    clean_data = functions.cleaned_data(data)
    bool_data = functions.conditon_spend(clean_data)
    mean_age, mean_income, max_sp, min_sp = functions.statistic(clean_data)
    print(f'CCustomers mean age is  {mean_age} year.  \n \n Mean income of customer is {mean_income}.\n \n Maximum Spendscore is {max_sp}. \n \n Minimum spendscore is {min_sp}. \n\n       New data is \n {bool_data}')


if __name__ == "__main__":
    main() 
