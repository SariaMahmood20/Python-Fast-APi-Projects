from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas import CartItemCreateRequest, CartItemResponse, CartItemUpdateRequest, CartResponse
from app.models import CartItems, Carts, User, Products
from app.api.dependencies import get_db, get_current_user
from app.repos import carts_repo

router=APIRouter(prefix="/cart", tags=["Cart"])

@router.post("/", response_model=CartResponse, status_code=status.HTTP_201_CREATED)
def create_cart(current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    cart_repo=carts_repo.CartRepository(db)
    cart=cart_repo.get_user_cart(current_user.id)
    if cart:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cart already exists for this user",
        )
    
    new_cart=Carts(user_id=current_user.id)
    cart_repo.create_cart(new_cart)
    db.commit()
    db.refresh(new_cart)
    return CartResponse(
        id=new_cart.id,
        user_id=new_cart.user_id,
        created_at=new_cart.created_at,
        updated_at=new_cart.updated_at,
        cart_items=[],
    )

@router.get("/", response_model=CartResponse)
def get_cart(current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    cart_repo=carts_repo.CartRepository(db)
    cart=cart_repo.get_user_cart(current_user.id)
    if not cart:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart not found",
        )
    cart_items=cart_repo.get_cart_items(cart.id)
    return CartResponse(
        id=cart.id,
        user_id=current_user.id,
        created_at=cart.created_at,
        updated_at=cart.updated_at,
        cart_items=cart_items,
    )

@router.get("/{cart_item_id}", response_model=CartItemResponse)
def get_cart_item_by_id(cart_item_id:str, current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    cart_repo=carts_repo.CartRepository(db)
    cart_item=cart_repo.get_cart_item_by_id(cart_item_id=cart_item_id)
    if not cart_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found",
        )
    cart=cart_repo.get_user_cart(current_user.id)
    if not cart or cart_item.cart_id != cart.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this cart item",
        )
    return cart_item

@router.patch("/{cart_item_id}", response_model=CartItemResponse)
def update_cart_item(cart_item_id:str, cart_item_data:CartItemUpdateRequest, current_user:User=Depends(get_current_user), db:Session=Depends(get_db)):
    cart_repo=carts_repo.CartRepository(db)
    cart_item=cart_repo.get_cart_item_by_id(cart_item_id)
    if not cart_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found",
        )
    cart=cart_repo.get_user_cart(current_user.id)
    if not cart or cart_item.cart_id != cart.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this cart item",
        )
    update_data=cart_item_data.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided to update",
        )
    for key, value in update_data.items():
        setattr(cart_item, key, value)
    cart_repo.update_cart_item(cart_item)
    db.commit()
    db.refresh(cart_item)
    return cart_item

@router.post("/add-to-cart", response_model=CartResponse)
def add_to_cart(
    item_data:CartItemCreateRequest,
    current_user:User=Depends(get_current_user),
    db:Session=Depends(get_db),
):
    cart_repo=carts_repo.CartRepository(db)
    cart=cart_repo.get_user_cart(current_user.id)
    if not cart:
        cart=Carts(user_id=current_user.id)
        cart_repo.create_cart(cart)

    existing_item=cart_repo.get_cart_item_by_cart_and_product(cart.id, item_data.product_id)
    if existing_item:
        existing_item.quantity += item_data.quantity
        cart_repo.update_cart_item(existing_item)
    else:
        new_item=CartItems(
            cart_id=cart.id,
            product_id=item_data.product_id,
            quantity=item_data.quantity,
        )
        cart_repo.add_cart_item(new_item)

    db.commit()
    db.refresh(cart)
    cart_items=cart_repo.get_cart_items(cart.id)
    return CartResponse(
        id=cart.id,
        user_id=current_user.id,
        created_at=cart.created_at,
        updated_at=cart.updated_at,
        cart_items=cart_items,
    )