#!/usr/bin/env python3
"""Probability distributions. Zero dependencies."""
import math, random

def normal_pdf(x, mu=0, sigma=1):
    return math.exp(-0.5*((x-mu)/sigma)**2) / (sigma*math.sqrt(2*math.pi))

def normal_cdf(x, mu=0, sigma=1):
    return 0.5*(1+math.erf((x-mu)/(sigma*math.sqrt(2))))

def normal_sample(mu=0, sigma=1):
    u1, u2 = random.random(), random.random()
    z = math.sqrt(-2*math.log(u1))*math.cos(2*math.pi*u2)
    return mu + sigma*z

def uniform_pdf(x, a=0, b=1):
    return 1/(b-a) if a<=x<=b else 0

def exponential_pdf(x, lam=1):
    return lam*math.exp(-lam*x) if x>=0 else 0

def exponential_sample(lam=1):
    return -math.log(1-random.random())/lam

def poisson_pmf(k, lam):
    return math.exp(-lam)*lam**k/math.factorial(k)

def binomial_pmf(k, n, p):
    c = math.comb(n, k)
    return c * p**k * (1-p)**(n-k)

def bernoulli_sample(p=0.5):
    return 1 if random.random() < p else 0

if __name__ == "__main__":
    print(f"N(0,1) at 0: {normal_pdf(0):.4f}")
    print(f"P(X<1.96): {normal_cdf(1.96):.4f}")
