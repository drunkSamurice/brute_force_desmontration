
* run this command on cmd to create list folder
mkdir list 

*Run this command to run wordlist_generator.py generated the password list
python wordlist_generator.py --id 1234567 --out lists/

Run bruteforce_client.py using this command to start login attemps replace the txt file with your own txt file.
python bruteforce_client.py --wordlist C:\Users\user\Desktop\lists\wordlist_1198024.txt --username student --log C:\Users\user\Desktop\attempts.log

*all logging attempts save to the attempts.log check this out to find the results.
