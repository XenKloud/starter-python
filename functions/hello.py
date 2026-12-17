# GET /hello?name=Ana
def handler(request, context):
    return {"hello": request.query.get("name", "there")}
