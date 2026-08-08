from app.accounts.schemas import AccountSchema
from app.accounts.models import Account

from app.crud.blueprint import create_crud_blueprint

bp = create_crud_blueprint(Account, AccountSchema, "/accounts")
