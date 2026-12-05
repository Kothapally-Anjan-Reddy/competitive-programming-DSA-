class Solution:
    def decryptMessage(self, s: str) -> str:
        decrypted=""
        curr=""
        digit=0

        for char in s:
            if char.isalpha():
                curr+=char
            elif char.isdigit():
                digit=digit*10+int(char)
            elif char.isspace():
                digit%=26
                for c in curr:
                    decrypted+=chr(((ord(c)-97-digit)%26)+97)
                decrypted+=" "
                curr=""
                digit=0
        
        digit%=26
        for c in curr:
            decrypted+=chr(((ord(c)-97-digit)%26)+97)

        return decrypted
