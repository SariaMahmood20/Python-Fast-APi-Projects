from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.models import Products, User
from app.repos import products_repo
from app.schemas import ProductCreateRequest, ProductsResponse, ProductUpdateRequest
from app.api.dependencies import required_admin, get_db, get_current_user

router=APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=list[ProductsResponse])
def get_products(current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    product_repo=products_repo.ProductRepository(db)
    return product_repo.get_products()

@router.get("/{product_id}", response_model=ProductsResponse)
def get_product_by_id(product_id:str, current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    product=products_repo.ProductRepository(db).get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product

@router.post("/", response_model=ProductsResponse, status_code=status.HTTP_201_CREATED)
def add_product(product_data:ProductCreateRequest, admin:User=Depends(required_admin), db:Session=Depends(get_db)):
    new_product=Products(**product_data.model_dump())
    products_repo.ProductRepository(db).add_product(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.patch("/{product_id}", response_model=ProductsResponse)
def update_product(product_id:str, product_data:ProductUpdateRequest, admin:User=Depends(required_admin), db:Session=Depends(get_db)):
    product_repo=products_repo.ProductRepository(db)
    product=product_repo.get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    update_data=product_data.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided to update",
        )
    for key, value in update_data.items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id:str, admin:User=Depends(required_admin), db:Session=Depends(get_db)):
    product_repo=products_repo.ProductRepository(db)
    product=product_repo.get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    product_repo.delete_product(product=product)
    db.commit()
    