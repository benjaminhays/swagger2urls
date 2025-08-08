# THIS IS A MIRROR -- https://git.benhays.org/BenHays42/swagger2urls
# swagger2urls

Extract paths and other information from Swagger / OpenAPI spec files

```sh
bhays@ben-mbp swagger2urls % ./swagger2urls.py -h
usage: swagger2urls.py [-h] [--output OUTPUT] [--replace-domain REPLACE_DOMAIN] [--verbose] [--wfuzz] [--methods] [--anki] url

Fetch Swagger API documentation and extract URLs.

positional arguments:
  url                   The URL of the Swagger API documentation

options:
  -h, --help            show this help message and exit
  --output OUTPUT       Output file to save the extracted URLs
  --replace-domain REPLACE_DOMAIN
                        Replace domain in the extracted URLs
  --verbose             Enable verbose output (contains summary of URLs)
  --wfuzz               Replace parameters with FUZZ in the output
  --methods             Include HTTP methods in the output
  --anki                Create Anki cards for each URL

bhays@ben-mbp swagger2urls % ./swagger2urls.py https://petstore.swagger.io/v2/swagger.json
Extracted URLs:
https://petstore.swagger.io/pet/{petId}/uploadImage
https://petstore.swagger.io/pet
https://petstore.swagger.io/pet/findByStatus
https://petstore.swagger.io/pet/findByTags
https://petstore.swagger.io/pet/{petId}
https://petstore.swagger.io/store/inventory
https://petstore.swagger.io/store/order
https://petstore.swagger.io/store/order/{orderId}
https://petstore.swagger.io/user/createWithList
https://petstore.swagger.io/user/{username}
https://petstore.swagger.io/user/login
https://petstore.swagger.io/user/logout
https://petstore.swagger.io/user/createWithArray
https://petstore.swagger.io/user
URLs saved to extracted_urls.txt
```
