from distributions import normal_pdf, normal_cdf, normal_sample, uniform_pdf, exponential_pdf, poisson_pmf, binomial_pmf, bernoulli_sample
import math
assert abs(normal_pdf(0) - 0.3989) < 0.01
assert abs(normal_cdf(0) - 0.5) < 0.01
assert abs(normal_cdf(1.96) - 0.975) < 0.01
samples = [normal_sample(0, 1) for _ in range(1000)]
assert abs(sum(samples)/len(samples)) < 0.2
assert uniform_pdf(0.5, 0, 1) == 1.0
assert uniform_pdf(2, 0, 1) == 0
assert exponential_pdf(0, 1) == 1.0
assert abs(poisson_pmf(0, 1) - math.exp(-1)) < 0.001
assert abs(binomial_pmf(5, 10, 0.5) - 0.2461) < 0.01
bs = [bernoulli_sample(0.5) for _ in range(1000)]
assert 0.4 < sum(bs)/len(bs) < 0.6
print("distributions tests passed")
