import hashlib
target = "8071748cdb9cee3a24e20d49c7d786ef92f35fad64150b84118dea9faaa5e4ee"
x = input("COMMAND> ").strip()
print("ACCEPTED" if hashlib.sha256(x.encode()).hexdigest()==target else "REJECTED")