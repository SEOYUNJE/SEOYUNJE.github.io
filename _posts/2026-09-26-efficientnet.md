---
layout: post
title: "EfficientNet"
date: 2026-09-26
categories: ["Deep Learning"]
description: "Rethinking Model Scaling for CNNs"
toc:
  sidebar: left
---

{% include_relative _toc.liquid %}

Tan & Le, ICML 2019 · [논문](https://arxiv.org/abs/1905.11946)

## Paper Summary ( better accuracy, better efficiency by scaling )

### \[ 이전 방법들 \]

가용 가능한 자원 내 더 높은 정확도(성능)을 얻고자 scaling을 진행하였다

image resolution, width, depth 세개 중에 하나만 골라 scaling하는 경향이 많았음

### \[ Efficient Background \]

새로운 scaling method를 제공

이를 통해 새로운 a family of model (efficientnet)을 발표

### \[ EfficientNet의 성능 \]

EfficientNet-B1: 7.6x smaller and 5.7x faster than ResNet-152

EfficientNet-b7: 8.4x smaller and 6.1x faster than Gpipe

### \[ EfficientNet 논문 저자들이 생각한 핵심 질문 \]

- cnn model을 더 높은 정확도와 더 나은 효율성을 얻게 scaling할 수 있는 principled method는 없을까?

### \[ Conventional scaling vs Compound Scaling \]

Conventional scaling:

→ resolution scaling 과 depth scaling 과 width scaling 세개의 scaling 기법 중 하나의 scaling만 적용하는 경우가 대부분이다

Compound Scaling:

→ 세개 요소 Scaling에 대해 다 한꺼번에 혼합해서 사용한다

### \[ Scaling에 관한 예전 연구 \]

일반적으로 img size를 크게 잡을수록 모델 성능이 증가하는게 잘 알려진 정설

ResNet: Depth Scaling에 치중 ( why? layer을 깊게 쌓아도 성능이 유지되거나 증가하나? )

→ ex) ResNet18, ResNet200 ( img\_size: 224x224 고정 )

| **모델** | **Layer 수** | **Params (M)** | **FLOPs (G)** | **Top-1 Acc (%)** | **Top-5 Acc (%)** |
| --- | --- | --- | --- | --- | --- |
| **ResNet-18** | 18 | 11.7M | 1.8G | 69.8 | 89.1 |
| **ResNet-34** | 34 | 21.8M | 3.7G | 73.3 | 91.3 |
| **ResNet-50** | 50 | 25.6M | 4.1G | 76.1 | 92.9 |
| **ResNet-101** | 101 | 44.5M | 7.9G | 77.4 | 93.6 |
| **ResNet-152** | 152 | 60.2M | 11.3G | 78.3 | 94.1 |

WidResNet, MobileNet: Width Scaling ( Channel )에 집중한다

### \[ EfficientNet 문제 정의 \]

기존 연구 방향: Layer 자체의 아키텍처 설계 or 개선에 집중

해당 연구: Layer는 그대로 두되, Depth, Channel, Resolution을 가용 가능한 memory랑 flops 내에서 최대한 scaling 해서 모델의 성능을 최대화하는 걸 목표로 한다.

단, 각 layer별로 다른 scaling을 적용 할 시, design space가 커지게 되므로 모든 layer에 동일한 constant ratio를 적용해 scaling을 진행한다

### \[ Scaling Dimensions: Depths \]

가장 흔한 scaling 기법 중 하나가 Depth Scaling이며 대표적으로 ResNet Family는 Depth Scaling을 통해서 만들어졌다

- deeper layers can capture richer and more complex features
- layer가 많아질수록 학습하는 시간 및 자원이 커져 부담이 존재한다
- 깊은 layer일수록 vanishing radient가 발생해 표현력이 붕괴된다.
- ResNet101 이랑 ResNet 1000 둘 다 비슷한 성능을 보인다
  - **특정 depth 이후 부터는 임계점에 도달해 성능 개선 없이 거의 동일한 성능을 보인다**.

### \[ Scaling Dimensions: Width \]

- 연구를 통해 model 더욱 wider할수록 더 많은 fine-grained feature를 얻을 수 있다
- **다만 wide하지만 shallow model는 high level feature를 얻기에는 어려움이 있다**

### \[ Scaling Dimensions: Resolution \]

- 이미지 사이즈를 키울수록 더 많은 정보가 담겨 있기에 더 fine-grained feature 포착 가능
- 다만, 해당 경우도 특정 ratio이상 기존 해상도보다 늘릴 경우 성능 한게에 도달한다

\[ CNN과 FLOPs 연산량 사이의 관계 \]

$$
\text{FLOPs} \propto H \times W \times K_h \times K_w \times C_{\text{in}} \times C_{\text{out}}
$$

| **요소** | **배수 증가** | **FLOPs 증가 폭** |
| --- | --- | --- |
| **Depth (d)** | 2배 | **2배** |
| **Width (w)** | 2배 | **4배** |
| **Resolution (r)** | 2배 | **4배** |

### \[ Parmater vs FLOPS vs Latency \]

| 지표 | 의미 | 특징 | 활용 상황 |
| --- | --- | --- | --- |
| **Parameters (파라미터 수)** | 모델이 학습해야 하는 가중치의 개수 | 모델 크기와 메모리 사용량을 직접적으로 결정 | 저장 공간, 메모리 제약 고려할 때 중요 |
| **FLOPs (연산량)** | 추론 시 수행되는 부동소수점 연산 횟수 | 이론적인 계산 복잡도 지표 | 모델 효율성 비교, 연구용 성능 평가 |
| **Latency (지연 시간)** | 실제 하드웨어에서 입력→출력까지 걸린 시간 | CPU, GPU, TPU, 모바일 칩 등 하드웨어에 따라 크게 달라짐 | 실사용 환경(앱, 서비스 배포)에서 가장 중요한 지표 |

- Inference Latency Comparsion
  - Latency is measured with batch size 1 on a sing core of Intel Xeon CPU E5-2690

### \[ EfficientNet Architectur Experiment \]

- FLOPS by α·β2 ·γ2 φ

- 이때 α·β2·γ2≈2 이렇게 제약을 걸어놓는다
- 이에, FLOPS는 2φ에 비례해서 증가한다
  - φ=1 → flops: 2배 증가
  - φ=2 → flops: 4배 증가

- NAS ( Neural Architecture Search ) 기법 사용
  - 목적함수: Accuracy, FLOPS ( multiple objective optimization )
  - ACC(m)×\[FLOPS(m)/T\]w
    - 이때 w=-0.07은 정확도와 FLOPS사이의 Trade off를 조절하는 hyperparameter
- EfficientNet-B0: NAS 기법으로 미리 지정한 Target FLOPS: 400M 내에서 최적화한 결과물
  - φ=1로 고정 ( 사용 가능한 자원이 2배 더 있다고 가정 )
  - grid search 진행 시, a=1.2, b=1.1, r=1.15
- EfficientNet B1 ~ B7: NAS를 다시 쓰지 않고 Compound Scaling 규치적으로 FLOPS를 단계적으로 증가시킴
  - EfficientNet-b0에서 구한 a=1.2, b=1.1, r=1.15을 상수로 고정
  - 여기서 φ=1 → 2 → 3 늘려가며 Compound Scaling 진행

### \[ EfficientNet Architecture Family \]

| 모델 | 입력 이미지 크기 | 파라미터 수 | FLOPs |
| --- | --- | --- | --- |
| **EfficientNet-B0** | 224 × 224 | 5.3M | 0.39B |
| **EfficientNet-B1** | 240 × 240 | 7.8M | 0.70B |
| **EfficientNet-B2** | 260 × 260 | 9.2M | 1.0B |
| **EfficientNet-B3** | 300 × 300 | 12M | 1.8B |
| **EfficientNet-B4** | 380 × 380 | 19M | 4.2B |
| **EfficientNet-B5** | 456 × 456 | 30M | 9.9B |
| **EfficientNet-B6** | 528 × 528 | 43M | 19B |
| **EfficientNet-B7** | 600 × 600 | 66M | 37B |
