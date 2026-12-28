class Solution(object):
    def addBinary(self, a: str, b: str) -> str:
        carry = 0
        index = -1
        if len(a) > len(b):
            long = a
            short = b
        else:
            long = b
            short = a

        bin_lst = ["0"] * (len(long) + 1)

        while index >= -len(bin_lst):
            if -index > len(long):
                num1 = 0
            else:
                num1 = long[index]
            if -index > len(short):
                num2 = 0
            else:
                num2 = short[index]
            temp_sum = int(num1) + int(num2) + carry
            if temp_sum == 2:
                temp_sum = 0
                carry = 1
            elif temp_sum > 2:
                temp_sum = 1
                carry = 1
            else:
                carry = 0
            bin_lst[index] = str(temp_sum)
            index-=1

        binary = self.remove_leading_zeros(bin_lst)
        return binary

    def remove_leading_zeros(self, binary):
        index = 0
        while index < len(binary) != 1:
            if binary[index] != '0':
                break
            elif binary[index] == '0':
                del binary[index]
                index = 0
                continue


        return "".join(binary)



s = Solution()
#print(s.addBinary("1111","1111"))
print(s.addBinary("11","1"))


