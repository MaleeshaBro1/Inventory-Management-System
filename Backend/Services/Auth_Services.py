from sqlalchemy.orm import Session
from Models.User import User
from Utils.Security import verify_pass, create_acct


class AuthServ:

    @staticmethod
    def auth_user(db: Session, username: str, password: str):
        user = db.query(User).filter(User.username == username).first()

        if not user or not user.is_active:
            return None
        
        if not verify_pass(password, user.password_hash):
            return None
        
        token = create_acct(
            data = {"user_id": user.id, "role": user.role}
        )

        return {
            "access_token" : token,
            "token_type" : "bearer",
        }