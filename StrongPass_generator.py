from abc import ABC,abstractmethod
import string
import random

class SecretKeyAbstract(ABC):
    @abstractmethod
    def key_secret(self,length=8):
        pass

class Numerickey_gen(SecretKeyAbstract):
    letters=string.digits
    def key_secret(self, length=8):
            return "".join(str(random.choice(self.letters)) for _ in range(length))

class LetterKeyGenerator(SecretKeyAbstract):
     letters=string.ascii_letters
     def key_secret(self, length=8):
                 return "".join(str(random.choice(self.letters)) for _ in range(length))
class MixedKeygenerator(SecretKeyAbstract):
      letters=string.ascii_letters+ string.digits
      def key_secret(self, length=8):
                       return "".join(str(random.choice(self.letters)) for _ in range(length))

generator_NumPASS=Numerickey_gen()
print(generator_NumPASS.key_secret())

generator_Letterpas=LetterKeyGenerator()
print(generator_Letterpas.key_secret())

generator_Mixpass=MixedKeygenerator()
print(generator_Mixpass.key_secret())