print("""

                    ========================================================================================
                                                                                                          
                    |                                  UNIT CONVERTOR                                      |    
                    |                                   ------------                                       |
                    |--------------------------------------------------------------------------------------|
                    |                                                                                      |
                    |    1. Convert Celcius To FahrenHeit                                                  |                                
                    |                                                                                      |
                    |    2. Convert Fahrenheit To Celcius                                                  |                                 
                    |                                                                                      |
                    |    3. Convert Kilometers Into Meters                                                 |
                    |                                                                                      |
                    |    4. Convert Meters To KiloMeters                                                   |
                    |                                                                                      |
                    |                                                                                      |                                                                                                                                      
                    ========================================================================================""")

def km_to_m(n):
    return n*1000

def m_to_km(n):
    return n/1000

def f_to_c(n):
    return (n - 32) * 5/9

def c_to_f(n):
    return (n * 9/5) + 32


choice = int(input("\nEnter The KeyBind To Perform The Conversion: "))

if choice == 1:
    n = float(input("\nEnter The Temperature In Celcius: "))
    print("\nTemperature In Fahrenheit: " , c_to_f(n))
if choice == 2:
    n = float(input("\nEnter The Temperature In Fahrenheit: "))
    print("\nTemperature In Celcius: " , f_to_c(n))
if choice == 3:
    n = float(input("\nEnter The Total Distance In KiloMeters: "))
    print("\nDistance In Meters: " , km_to_m(n))
if choice == 4:
    n = float(input("\nEnter The Total Distance In Meters: "))
    print("\nTotal Distance In KiloMeters: " , m_to_km(n))
else:
    print("\nEnter Correct KeyBind!")