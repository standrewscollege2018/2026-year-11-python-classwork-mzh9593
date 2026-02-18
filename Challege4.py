#This code checks if the barcode is 13 digits long and then tells you the country code, manufacturer code, product code and the check digit.
barcode = (input('Please enter a barcode: '))
if len(barcode) == 13:
    country = barcode[0:2]
    manufacturer = barcode[2:7]
    product = barcode[7:12]
    check = barcode[12:13]
    print(f'The country code is {country}')
    print(f'The manufacturer code is {manufacturer}')
    print(f'The procduct code is {product}')   
    print(f'The check digit is {check}')
else:
    print('That barcode is not 13 digits')
