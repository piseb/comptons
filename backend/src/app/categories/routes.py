from app.categories.models import Category
from app.categories.schemas import CategorySchema
from app.crud.blueprint import create_crud_blueprint

bp = create_crud_blueprint(Category, CategorySchema, "/categories")
