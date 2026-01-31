#file processing
'''

open()= membuka file dengan mode tertentu ("r", "w", dll)
read() = membaca file
write()= menulis file
close()= menutup file


file = open
'''

file = open("./test.txt", "r")
konten = file.read()
print(konten)
file.close()