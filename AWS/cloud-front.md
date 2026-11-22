# AWS CloudFront

## Managed Policy

Managed policy는 AWS가 일반적인 용도에 맞춰 제공하는 preset이며 cache behavior에 연결한다.

### 요청 처리

1. `Cache policy`가 cache key와 TTL을 정한다. cache key에 포함한 header, cookie, query string은 origin request에도 자동으로 전달된다.
2. cache hit이면 저장된 객체를 반환하고, cache miss 또는 재검증이 필요하면 origin request를 보낸다.
3. `Origin request policy`는 cache key에 포함하지 않으면서 origin에만 필요한 값을 추가로 전달한다.

응답을 구분하는 값은 `Cache policy`, origin에만 필요한 값은 `Origin request policy`로 관리한다.

### 응답 처리

`Response headers policy`는 cache 또는 origin에서 응답을 가져온 뒤 viewer에게 보내기 직전에 CORS, 보안, custom header를 추가하거나 제거한다. 따라서 cache hit와 miss 모두에 적용된다.

origin 응답에 같은 header가 있으면 `Origin override`로 우선값을 정한다. `Yes`이면 origin 값을 무시하고 policy 값을 사용한다.

### CORS 설정

Origin 서버 대신 CloudFront가 viewer response에 CORS header를 추가할 때 사용한다. cache hit와 miss에 같은 규칙이 적용된다.

- managed `SimpleCORS`, `CORS-With-Preflight`는 모든 Origin(`*`)을 허용한다. 특정 도메인만 허용하려면 custom policy를 사용한다.
- custom policy의 `Access-Control-Allow-Origin` 목록(`AccessControlAllowOrigins`)에서 허용 Origin을 지정한다. CloudFront는 viewer 요청과 일치하는 Origin 하나를 응답한다.
- `Policies → Response headers`에서 생성하고 `Distribution → Behaviors → Edit`에서 대상 Behavior에 연결한다.

### CORS cache key 결정

- Origin 서버가 요청의 `Origin`에 따라 응답 내용이나 CORS 헤더를 바꾸면 `Origin`을 cache key에 포함한다.
- `Origin request policy`에만 포함하면 origin에는 전달되지만 Origin별 cache entry는 분리되지 않으므로 동적 CORS 응답이 잘못 재사용될 수 있다.
- Origin 서버의 응답이 항상 같거나 CloudFront가 `Response headers policy`로 CORS를 처리하면 `Origin`을 cache key에서 제외할 수 있다. CloudFront가 cache 이후에 허용 Origin을 판별하므로 하나의 객체를 공유해 cache 효율을 유지한다.

### 참고

- [Cache Policy와 Origin Request Policy의 관계](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-how-origin-request-policies-and-cache-policies-work-together.html)
- [Response Headers Policy 생성](https://docs.aws.amazon.com/ko_kr/AmazonCloudFront/latest/DeveloperGuide/creating-response-headers-policies.html)
- [Managed Response Headers Policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-response-headers-policies.html)
- [Response Headers Policy 처리 순서](https://aws.amazon.com/blogs/networking-and-content-delivery/amazon-cloudfront-introduces-response-headers-policies/)

## 접근제한

<https://docs.aws.amazon.com/ko_kr/AmazonCloudFront/latest/DeveloperGuide/SecurityAndPrivateContent.html>

## 캐시 만료

<https://docs.aws.amazon.com/ko_kr/AmazonCloudFront/latest/DeveloperGuide/Expiration.html#ExpirationDownloadDist>
