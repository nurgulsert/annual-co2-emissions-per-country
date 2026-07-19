import csv
import math
import matplotlib.pyplot as plt

def load_co2_data(filename):
    co2_data = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader: 
                try:
                    row['Year'] = int(row['Year'])
                    row['Emission'] = float(row['Annual CO₂ emissions'])
                    
                    co2_data.append(row)
                except ValueError:
                    continue 
    except FileNotFoundError:
        print(f"Error: {filename} hasn't found!")
    
    return co2_data

def load_pop_data(filename):
    pop_data = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    key = f"{row['Entity']}-{row['Year']}"
                    pop_data[key] = float(row['Population (historical)'])
                except ValueError:
                    print(f"Warning: Skipping invalid data.")
                    continue
    except FileNotFoundError:
        print(f"Error: {filename} hasn't found!")
    return pop_data

def save_co2_data(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8', newline='') as file:
            fieldnames = ['Entity', 'Code', 'Year', 'Annual CO₂ emissions']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for item in data:
                writer.writerow({
                    'Entity': item['Entity'],
                    'Code': item.get('Code', ''),
                    'Year': item['Year'],
                    'Annual CO₂ emissions': item['Emission']
                })
    except Exception as e:
        print(f"Kaydedilirken hata oluştu: {e}")
#--------------------------------------------------------------
def create_data(data):
    print("\n--- Add new data ---")
    entity = input("Country name: ")
    code = input("Country code: ")
    try:
        year = int(input("Year: "))
        emission = float(input("CO2 emission value: "))
    except ValueError:
        print("Error: The year and emission number must be numeric!")
        return

    for item in data:
        if item['Entity'].lower() == entity.lower() and item['Year'] == year:
            print("WARNING: A record for this country and year already exists in the system!")
            return

    data.append({'Entity': entity, 'Code': code, 'Year': year, 'Emission': emission})
    print("Great! The new entry has been successfully added.")

def read_data(data):
    print("\n--- Data Reading Menu ---")
    print("1. View all records for a specific year")
    print("2. View all records for a specific country")
    print("3. View records within a specific emission range")
    choice = input("Your choice (1/2/3): ")

    if choice == '1':
        try:
            year_search = int(input("Enter the year: "))
            found = False
    
            print(f"\n{'Country':<35} | {'Emission':<15}")
            print("-" * 53)
            
            for item in data:
                if item['Year'] == year_search:
                    print(f"{item['Entity']:<35} | {item['Emission']:<15}")
                    found = True
            
            if not found:
                print("No records were found for this year.")
        except ValueError:
            print("Invalid year!")

    elif choice == '2':
        country_search = input("Enter the country name: ")
        found = False
        print(f"\n{'Year':<10} | {'Emission':<15}")
        print("-" * 28)
        for item in data:
            if item['Entity'].lower() == country_search.lower():
                print(f"{item['Year']:<10} | {item['Emission']:<15}")
                found = True
        if not found:
            print("No records were found for this country.")

    elif choice == '3':
        try:
            min_val = float(input("Min emission: "))
            max_val = float(input("Max emission: "))
            found = False 
            print(f"\n{'Country':<35} | {'Year':<10} | {'Emission':<15}")
            print("-" * 66)
            
            for item in data:
                if min_val <= item['Emission'] <= max_val:
                    print(f"{item['Entity']:<35} | {item['Year']:<10} | {item['Emission']:<15}")
                    found = True
            if not found:
                print("No records were found for this range.")
        except ValueError:
            print("Please enter valid numbers!")
    else:
        print("Invalid choice.")

def update_data(data):
    print("\n--- Update Data ---")
    country = input("Country name to be updated: ")
    try:
        year = int(input("Year to be updated: "))
        for item in data:
            if item['Entity'].lower() == country.lower() and item['Year'] == year:
                new_emission = float(input("Enter new value: "))
                item['Emission'] = new_emission
                print("The record has been successfully updated!")
                return
        print("Error: No records were found for the specified country and year.")
    except ValueError:
        print("Error: 'Year' and 'emission' must be numbers.")

def delete_data(data):
    print("\n--- Delete Data ---")
    country = input("Country name to be deleted: ")
    
    try:
        year = int(input("The year to be deleted: "))
    except ValueError:
        print("Error: Invalid year format!")
        return

    for item in data:
        if item['Entity'].lower() == country.lower() and item['Year'] == year:
            data.remove(item)  
            print("The record has been successfully deleted!")
            return 

    print("Error: No records found to delete.")

#-------------------------------------------------------------------

def above_threshold(data):
    try:
        year = int(input("Enter the year: "))
        threshold = float(input("Enter the emission threshold: "))
        found = False
        for item in data:
            if item['Year'] == year and item['Emission'] > threshold:
                print(f"Entity: {item['Entity']}, Emission: {item['Emission']}")
                found = True
        if not found:
            print("No country matching these criteria was found.")
    except ValueError:
        print("Please enter valid numbers.")

def country_comparison(data):
    country1 = input("First country: ")
    country2 = input("Second country: ")
    try:
        year = int(input("Year to compare: "))
        val1, val2 = None, None
        
        for item in data:
            if item['Year'] == year:
                if item['Entity'].lower() == country1.lower():
                    val1 = item['Emission']
                elif item['Entity'].lower() == country2.lower():
                    val2 = item['Emission']
        
        if val1 is not None and val2 is not None:
            print(f"\n{year} Compare:")
            print(f"{country1}: {val1}")
            print(f"{country2}: {val2}")
            if val1 > val2:
                print(f"{country1} is greater emission.")
            elif val2 > val1:
                print(f"{country2} is greater emission.")
            else:
                print("Equal emissions.")
        else:
            print("Data for this year could not be found for the specified countries.")
    except ValueError:
        print("Invalid year.")

def year_to_year(data):
    country = input("Country name: ")
    try:
        year1 = int(input("First year: "))
        year2 = int(input("Second year: "))
        val1, val2 = None, None
        
        for item in data:
            if item['Entity'].lower() == country.lower():
                if item['Year'] == year1:
                    val1 = item['Emission']
                elif item['Year'] == year2:
                    val2 = item['Emission']
                    
        if val1 is not None and val2 is not None:
            difference = val2 - val1

            print(f"Difference: {difference:.2f}")
 
            if val1 != 0:
                percent = (difference / val1) * 100
                print(f"Percentage Change: %{percent:.2f}")
            else:
                print("Percentage Change: Undefined (Initial value is zero)")
                
        else:
            print("Data is not found.")

    except ValueError:
        print("Invalid year.")

def average_emission(data):
    country = input("Country name: ")
    try:
        start_year = int(input("Start year: "))
        end_year = int(input("End year: "))
        total = 0
        count = 0
        for item in data:
            if item['Entity'].lower() == country.lower() and start_year <= item['Year'] <= end_year:
                total += item['Emission']
                count += 1
        if count > 0:
            average= total / count
            print(f"Average emission for {country}: {average:.2f}")
        else:
            print("No data available for this range.")
    except ValueError:
        print("Invalid year.")

def emission_intensity(co2_data, pop_data):
    country = input("Country name: ")
    try:
        year = int(input("Year: "))
        emission_value = None 
        population_value = None 
        
        for item in co2_data:
            if item['Entity'].lower() == country.lower() and item['Year'] == year:
                emission_value = item['Emission']
                break 
        search_key = f"{country}-{year}"
        for key in pop_data:
            if key.lower() == search_key.lower():
                population_value = pop_data[key]
                break
                
        if emission_value is not None and population_value is not None:
            if population_value > 0:
                result = emission_value / population_value
                print(f"Intensity (Per Capita): {result:.3f}")
            else:
                print("Error: Population value is zero.")
        else:
            print("Error: Emission or Population data is missing.")

    except ValueError:
        print("Invalid year input. Please enter a number.")

def trend_analysis(data): 
    country = input("Country name: ")
    try:
        end_year = int(input("End year: "))
        y1, y2, y3 = end_year - 2, end_year - 1, end_year
        v1, v2, v3 = None, None, None
        
        for item in data:
            if item['Entity'].lower() == country.lower():
                if item['Year'] == y1: v1 = item['Emission']
                if item['Year'] == y2: v2 = item['Emission']
                if item['Year'] == y3: v3 = item['Emission']
                
        if v1 is not None and v2 is not None and v3 is not None:
            if v1 < v2 < v3:
                print(f"{country} has shown a CONSISTENT INCREASE over the last 3 years ({y1}-{y3}).")
            elif v1 > v2 > v3:
                print(f"{country} has shown a CONSISTENT DECREASE over the last 3 years ({y1}-{y3}).")
            else:
                print(f"{country} emissions are fluctuating (no consistent increase or decrease).")
        else:
            print("Error: Data for all of the last 3 years was not found.")
    except ValueError:
        print("Invalid year input.")

def sort_emissions(data): 
    country = input("Country: ")
    try:
        start = int(input("Start Year: "))
        end = int(input("End Year: "))
        order = input("Order (A/D): ").upper()
    except ValueError:
        print("Invalid input! Please enter numbers for years.")
        return

    results = []
    for item in data:
        if item['Entity'].lower() == country.lower() and start <= item['Year'] <= end:
            results.append([item['Emission'], item['Year']])

    if not results:
        print("No data found for these criteria.")
        return

    results.sort()  
    if order == 'D':
        results.reverse()
    print(f"\n--- {country} Sorted Emissions ---")
    for row in results:
        print(f"Year: {row[1]} | Emission: {row[0]}")

#---------------------------------------------------------------------
def summary_report(data):
    country = input("Country name for report: ")
    try:
        n = int(input("Enter the number of years to analyze (n): "))
        
        country_data = []
        for item in data:
            if item['Entity'].lower() == country.lower():
                country_data.append([item['Year'], item['Emission']])
                
        if not country_data:
            print("No data available for this country.")
            return
            
        country_data.sort() #sorting by years
        
        historical_min = country_data[0][1] 
        min_year = country_data[0][0] 
        historical_max = country_data[0][1]
        max_year = country_data[0][0]
        
        for val in country_data:
            if val[1] < historical_min:
                historical_min = val[1]
                min_year = val[0]
            if val[1] > historical_max:
                historical_max = val[1]
                max_year = val[0]      
                
        recent_data = country_data[-n:] 
        total = 0
        for val in recent_data:
            total += val[1]
        avg = total / len(recent_data)
        variance_sum = 0
        for val in recent_data:
            variance_sum += (val[1] - avg) ** 2
        std_dev = math.sqrt(variance_sum / len(recent_data))
        
        print("\n" + "="*35)
        print(f"--- {country.upper()} SUMMARY REPORT ---")
        print(f"Historical Minimum: {historical_min} (Year: {min_year})")
        print(f"Historical Maximum: {historical_max} (Year: {max_year})")
        print(f"Average for the last {len(recent_data)} years: {avg:.2f}")
        print(f"Standard Deviation for the last {len(recent_data)} years: {std_dev:.2f}")
        print("="*35)
        
    except ValueError:
        print("Invalid number input.")

def plot_emissions(data):
    country = input("Country name for the plot: ")
    try:
        start_year = int(input("Start year: "))
        end_year = int(input("End year: "))
        
        x_years = []
        y_emissions = []
        
        for item in data:
            if item['Entity'].lower() == country.lower() and start_year <= item['Year'] <= end_year:
                x_years.append(item['Year'])
                y_emissions.append(item['Emission'])
                
        if not x_years:
            print("No data found to plot in this range.")
            return

        plt.bar(x_years, y_emissions, color='blue')
        plt.title(f"{country} Annual CO2 Emissions ({start_year}-{end_year})")
        plt.xlabel("Years")
        plt.ylabel("Emission Value")
        plt.show()
        
    except ValueError:
        print("Invalid year input.")
#------------------------------------------------------------------------
def main():
    print("Welcome to the system!")
    co2_dataset = load_co2_data('annual-co2-emissions-per-country.csv')
    pop_dataset = load_pop_data('population.csv')
    
    if len(co2_dataset) == 0:
        print("Warning! The CO2 dataset is empty. Make sure your CSV file is in the project folder.")
        
    while True:
        print(" GLOBAL CO2 EMISSION ANALYSIS SYSTEM")
        print("========================================")
        print("1. Add Data (Create)") #veri ekleme
        print("2. Read / Search Data") #dosyadan veri okuma
        print("3. Update Data") #veri güncelleme
        print("4. Delete Data")#veri silme
        print("5. Countries exceeding the threshold") #eşik değerini aşan ülkeler
        print("6. Compare the two countries") #ülke karşılaştırma
        print("7. Year-over-year change") #yıllar arası değişim
        print("8. Average emissions") #ortalama emisyon
        print("9. Emission intensity") #kişi başına emisyon
        print("10. Trend analysis for the past three years")# son üç yılın trend analizi
        print("11. Sort Data") #verileri sırala
        print("12. Generate Country Summary Report") #ülke özet raporu oluştur
        print("13. Plot Emissions Chart (Bar Chart)") #emisyon grafiği çiz
        print("0. Exit")
        print("========================================")
        
        choice = input("Please select the action you wish to take: ")
        
        if   choice== '1': create_data(co2_dataset)
        elif choice== '2': read_data(co2_dataset)
        elif choice== '3': update_data(co2_dataset)
        elif choice== '4': delete_data(co2_dataset)
        elif choice== '5': above_threshold(co2_dataset)
        elif choice== '6': country_comparison(co2_dataset)
        elif choice== '7': year_to_year(co2_dataset)
        elif choice== '8': average_emission(co2_dataset)
        elif choice== '9': emission_intensity(co2_dataset, pop_dataset)
        elif choice== '10': trend_analysis(co2_dataset)
        elif choice== '11': sort_emissions(co2_dataset)
        elif choice== '12': summary_report(co2_dataset)
        elif choice== '13': plot_emissions(co2_dataset)
        elif choice== '0':
            print("The program has been ended.")
            break
        else:
            print("Invalid selection.Please try again.")


if __name__ == '__main__':
    main()