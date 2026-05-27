# Get one product
curl "http://127.0.0.1:8000/api/products/1/"

# Patch
curl -X PATCH "http://127.0.0.1:8000/api/products/1/" \
  -H "Content-Type: application/json" \
  -d '{"price":"599.99"}'

# Delete
curl -X DELETE "http://127.0.0.1:8000/api/products/1/"

#post product
curl -X POST "http://127.0.0.1:8000/api/products/" \
  -H "Content-Type: application/json" \
  -d '{"name":"Phone","price":"499.99","description":"New phone","quantity":3}'

#get user
curl "http://127.0.0.1:8000/api/users/"

#post user
curl -X POST "http://127.0.0.1:8000/api/users/" \
  -H "Content-Type: application/json" \
  -d '{"username":"test1","email":"test1@example.com","password":"MyStrongPass123"}'

#patch user
curl -X PATCH "http://127.0.0.1:8000/api/users/1/" \
  -H "Content-Type: application/json" \
  -d '{"email":"new@example.com"}'

#delete user
curl -X DELETE "http://127.0.0.1:8000/api/users/1/"
