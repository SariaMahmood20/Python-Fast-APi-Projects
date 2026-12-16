#E-Commerce Product Inventory RBAC (Role Based Access Control) System

This is going ot be the second project for my backend journey

## Features:

- User Auth
- Product CRUD
- Cart CRUD 
- Roles
- User (Can Read Product | Can Create, Read, Update and Delete Cart)
- Admin (Can Create, Read, Update and Delete Product)


## UseCases

--------USER FLOW--------

- User logs in
- Fetches products
- Selects product
- Adds to cart if product.quantity!=0
- Can:
  - Remove the product from the cart
  - Edit the product from the cart (Just add or subtract the quantity)

--------ADMIN FLOW--------

- Admin logs in
- Fetches the products
- Select a product
- If quantity is low he can increase the quantity
- He can delete the product
- He can add a new product


## Approach

--------------------------------

Dec 1st, 2026 | 12:38pm
I am unsure about the permissions stuff in the database design. We could do the role by simple strings, but that is not the right way to pull this off. I think I we can work on permissions with the entity type?
So, Permissions table is going to have the three-four columns [can_read, can_write, can_delete, can_update]. We can set all these against the column as role. And maybe we could create role ids as well and rather
than sending the texts of the actual roles we can simply pass the role_id to the user, use the permissions table to decide if user can make those actions. So let me update the permissions table for the record:

Permissions {} //Before
Permissions {id, name, can_read, can_write, can_delete, can_update??}  //After

Users {id, name, email, hashed_pass, created_at, role}  //Before
Users {id, name, email, hashed_pass, created_at, role_id}  //After

---------------------------------

Dec 1st, 2026 | 1:00pm
Permissions has a major flaw. We can see that permissions has 4 permissions but those permissions indicate to which entity? Is it the product that they can read and write? Or is it the cart? So we need 
something of a better solution here for the permissions. Never thought I would recommend that, because according to me that was a really bad decision and it could bloat up the codebase, but AI has suggested 
that as a solution so I guess it might not be that bug of a bloat I have a recommendation for that. We can stick to the Role Enums. We dont have to worry about the permissions itself. Right now we just need 
to be aware of the two roles [admin, user]. So maybe we could add a dependency in the router as is_admin or something? If that's true then we know it's the admin, can perform the admin tasks.

Permissions //Removed

Users {id, name, email, hashed_pass, role, created_at} //Updated


## Relational Database Design

Users {id, name, email, hashed_pass, role, created_at}
Products {id, title, description, quantity, is_active, created_at}
Cart {id, user_id, created_at}
CartItems {id, cart_id, product_id, quantity, created_at}


Enum user_role{
  customer
  admin
}

Table users{
  id str [primary key]
  name str
  email str
  hashed_pass str
  role user_role 

}

Table products{
  id str [primary key]
  title str
  description str
  quantity int
  is_actrive bool
  created_at datetime
}

Table cart{
  id str [primary key]
  user_id str [unique, ref:> users.id]
  created_at datetime
}

Table cart_items{
  id str [primary key]
  cart_id str [ref:> cart.id]
  product_id str [ref:>products.id]
  quantity int 
  created_at datetime
}

