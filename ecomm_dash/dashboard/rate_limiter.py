import redis
from rest_framework.response import Response
from rest_framework.exceptions import Throttled


redis_client = redis.StrictRedis(host="localhost",port="6379",db=0,decode_responses=True)

def rate_limit(max_request:int , time_window:int):
    def decorator(func):
        def wrapper(self,request,*args,**kwargs):
            client_id = request.user.id if request.user.is_authenticated else request.META.get('REMOTE_ADDR')
            end_point = request.path
            redis_key = f"rate_limit:{client_id}:{end_point}"

            current_requests = redis_client.get(redis_key)

            if current_requests is None:
                redis_client.set(redis_key,1,ex=time_window)
            elif int(current_requests) < max_request:
                redis_client.incr(redis_key)
            else:
                retry_after = redis_client.ttl(redis_key)
                raise Throttled(detail=f"Limit Exceeds. Please retry after {retry_after} seconds.")
            
            return func(self,request,*args,**kwargs)
        return wrapper
    return decorator
