coins = 10 ** 8
def to_atoms(amount: str) -> int:
   if not amount.isascii:
      raise ValueError("invalid characters")
   
   if not "." in amount :
      if amount.isdigit()== False:
         raise ValueError("not a number")
      return int(amount) * coins
   else:
      whole,fraction =amount.split(".")
      if whole.isdigit() == False or fraction.isdigit()== False :
        raise ValueError("not number")
      fraction= fraction.ljust(8,"0") 
      if len(fraction)>8:
        raise ValueError("inavlid")
      return int(whole)* coins +int(fraction) 
def from_atoms(atoms: int) -> str:
    if type(atoms) is not int or atoms<0 :
       raise ValueError("invalid")
    whole= atoms//coins  # because we wanted to avoid floating point arithmetic
    fraction = atoms%coins
    return str(whole) + "." + str(fraction).zfill(8)
