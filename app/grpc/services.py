
from concurrent import futures

import grpc
from jose import JWTError, jwt

from app.config import settings
from app.grpc import auth_pb2, auth_pb2_grpc
from app.models import user as user_model
from app.models.database import SessionLocal


class AuthService(auth_pb2_grpc.AuthServiceServicer):
    def ValidateToken(self, request, context):
        try:
            payload = jwt.decode(
                request.token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
            )
            email: str = payload.get("sub")
            if email is None:
                return auth_pb2.ValidateTokenResponse(is_valid=False, user_id=0)
        except JWTError:
            return auth_pb2.ValidateTokenResponse(is_valid=False, user_id=0)

        db = SessionLocal()
        user = db.query(user_model.User).filter(user_model.User.email == email).first()
        db.close()

        if user is None:
            return auth_pb2.ValidateTokenResponse(is_valid=False, user_id=0)

        return auth_pb2.ValidateTokenResponse(is_valid=True, user_id=user.id)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    auth_pb2_grpc.add_AuthServiceServicer_to_server(AuthService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
