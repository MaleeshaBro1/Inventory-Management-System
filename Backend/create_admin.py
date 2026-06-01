from Database import SessionLocal
from Models.User import User
from Utils.Security import hash_pass

def create_admin():
    db = SessionLocal()

    username = "admin"
    password = "12345678"

    user_existance = db.query(User).filter(User.username == username).first()
    if user_existance:
        print("Admin user already exists.")
        return
    
    user =  User (
        username = username,
        password_hash = hash_pass(password),
        role = "admin",
        is_active = True
    )

    db.add(user)
    db.commit()
    db.close()

    print("Admin user created successfully.")

if __name__ == "__main__":
    create_admin()
