import json
import pathlib
import sys
from fractions import Fraction as F

raw = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name('constants.json')).read_text()
c = json.loads(raw)
mu = F(*c['knowledge_failure_upper'])
gmax = F(*c['gap_upper'])
e_div = c['epsilon_divisor']
q_mult = c['Q_multiplier']
round_pen = c['round_penalty']
wi_mult = c['WI_multiplier']
threshold = c['delta_threshold_multiplier']

# For every positive g, Q >= q_mult/g, so 12/Q <= 12*g/q_mult.
# Compare coefficients after cancelling the strictly positive g.
first_slack_coefficient = 1 - F(round_pen, q_mult) - F(1, e_div)
assert first_slack_coefficient == F(1, 2) > 0

# For every q,Q > 0, delta <= 1/(threshold*q*Q**2)**2
# gives wi_mult*q*Q**2*sqrt(delta) <= wi_mult/threshold.
second_lhs_upper = 2 * mu + F(wi_mult, threshold)
second_rhs_lower = 1 - gmax / e_div
assert second_lhs_upper == F(9, 16)
assert second_rhs_lower == F(15, 16)
assert second_lhs_upper < second_rhs_lower
print('first_slack_coefficient=' + str(first_slack_coefficient))
print('second_lhs_upper=' + str(second_lhs_upper))
print('second_rhs_lower=' + str(second_rhs_lower))
print('UNIQUE_SNARG_PARAMETER_CHECK: PASS')

# Default header extraction: each of eight trials fails with probability
# at most (1+1/4)/2=5/8, plus a union bound on nonce collisions.
header_failure = F(5, 8)**8 + F(28, 2**13)
assert header_failure == F(447969, 16777216)
assert header_failure < F(1, 32)
print('header_failure_upper=' + str(header_failure))
print('HEADER_EXTRACTION_ARITHMETIC: PASS')

# Low-query class: compare the exact first-inequality constants.
low_first_lhs = F(1,16) + F(3,4) + F(12,384)
assert low_first_lhs == F(27,32) < F(7,8)

# Formal linear expressions as coefficient vectors for [a,b,c,d,e,gamma,Tbeta].
# q*k*Q^2*sqrt(delta) has n exponent a+3d+c/4 and
# t exponent b+3e-gamma/4. beta is gamma/4-b-3e.
def plus(*vectors):
    return tuple(sum(entries,F(0)) for entries in zip(*vectors))
def scale(r,v):
    return tuple(r*x for x in v)
# Basis order [a,b,c,d,e,gamma]. Derive, rather than assume, the
# two exponent vectors from the q, k, Q^2 and sqrt(delta) factors.
q_n=(F(1),F(0),F(0),F(0),F(0),F(0))
k_n=(F(0),F(0),F(0),F(1),F(0),F(0))
privacy_n=(F(0),F(0),F(1,4),F(0),F(0),F(0))
q_t=(F(0),F(1),F(0),F(0),F(0),F(0))
k_t=(F(0),F(0),F(0),F(0),F(1),F(0))
privacy_t=(F(0),F(0),F(0),F(0),F(0),F(-1,4))
n_exponent_coeff=plus(q_n,k_n,scale(2,k_n),privacy_n)
t_exponent_coeff=plus(q_t,k_t,scale(2,k_t),privacy_t)
beta_coeff=(F(0),F(-1),F(0),F(0),F(-3),F(1,4))
assert all(x+y==0 for x,y in zip(beta_coeff,t_exponent_coeff))
assert n_exponent_coeff==(F(1),F(0),F(1,4),F(3),F(0),F(0))
assert 80*8*384**2 == 94371840
print('low_query_first_lhs=' + str(low_first_lhs))
print('low_query_t_exponent=-beta')
print('low_query_constant_before_sqrt3_B_D3_Aquarter=94371840')
assert 94371840*2*2**3 == 1509949440
print('coordinate_SNARG_constant_before_sqrt3_Aquarter=1509949440')
print('COORDINATE_COMPOSITION_ARITHMETIC: PASS')
print('LOW_QUERY_EXPONENT_CHECK: PASS')

# Q elimination and exact default-regime denominators.
assert 80*12**2 == 11520
necessary_sqrt_denom = 11520*8*2**3*16
assert necessary_sqrt_denom == 11796480
assert 2*2*8**3 == 2048
assert 3*(2*2*8**3) == 6144
assert 80*8*2*96**2 == 11796480
print('necessary_sqrt_delta_denominator_per_t=' + str(necessary_sqrt_denom))
print('constant_round_gap_coefficient=6144')
assert 80*25**2 == 50000
assert F(80*25**2,100000) == F(1,2)
assert F(12,24) > F(1,4)
print('parameter_feedback_sufficient_WI_coefficient=1/2')
print('PARAMETER_FEEDBACK_CHECK: PASS')

# The reply-budget obstruction uses exact cancellation of ln(2).
assert F(2,8) == F(1,2)**2
reply_delta=F(1,2)+F(1,16)
reply_mu=F(1,8)+F(7,8)*F(1,32)
assert reply_delta == F(9,16)
assert reply_mu == F(39,256)
assert 2*reply_mu+reply_delta == F(111,128)<F(7,8)
assert 3*8 == 24
print('reply_budget_output_distance_upper=9/16')
print('reply_budget_knowledge_plus_distance_upper=111/128')
print('REPLY_BUDGET_BARRIER_ARITHMETIC: PASS')

# Exact all-positive-x certificate for the inherited-parameter comparison.
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
factored=polymul([9,-6,1],[3,14,27])
expanded=[27,108,162,-148,27]
assert factored == expanded
assert expanded == [27,4*27,6*27,4*27-256,27]
assert F(80*12**2,24) == 480
assert F(2*2**2,24) == F(1,3)
assert F(16,9)>1
print('inherited_gap_factorization_coefficients='+str(factored))
print('inherited_gap_constant_round_minimum=16/9')
print('inherited_gap_many_round_coefficient_before_ln2_factors=480')
print('INHERITED_PARAMETER_GAP_CHECK: PASS')
# Published somewhere-extractable BARG model: retain the index-test factor 2.
assert F(1,2)+F(1,2)*F(1,8)==F(9,16)
assert F(2)*F(1,32)+F(1,16)==F(1,8)
dmp_first=F(3,4)+F(24,768)
assert dmp_first==F(25,32)<F(7,8)
assert 80*8*2*768**2*2==1509949440
assert 1+F(1,4)*8==3
print('indexed_CRS_test_factor=2')
print('DMP_first_lhs='+str(dmp_first))
print('DMP_MODEL_PARAMETER_CHECK: PASS')

# Strong reply-budget constant: sqrt(2 ln(2) L/t) <= 31/32.
strong_mu=F(1,256)+F(255,256)*F(1,4096)
strong_delta=F(31,32)+F(1,256)
assert strong_mu==F(4351,1048576)
assert 2*strong_mu+strong_delta==F(514303,524288)<F(63,64)
from math import comb, factorial
exp_lower=sum(F(7,10)**i/F(factorial(i)) for i in range(5))
assert exp_lower>2  # so ln(2)<7/10
assert F(961)>F(1296)*F(7,10)
assert F(14415)/(F(16)*F(3,2)*F(7,10))>850
# Direct transcript-event enumeration, independent of the binomial formula.
# Every fixed auxiliary assignment has the same signed event difference.
from itertools import product
for h in range(1,8):
    p=F(comb(h-1,h//2),2**(h-1))
    for aux in product([0,1],repeat=h-1):
        counts=[0,0]
        for r in product([0,1],repeat=h):
            for target in [0,1]:
                bits=(target,)+aux
                z=int(2*sum(x^y for x,y in zip(bits,r))>h)
                counts[target]+=z^r[0]
        assert F(counts[1]-counts[0],2**h)==p
    assert p*p>=F(1,2*h)
# Universal central-binomial induction reduces to this coefficient identity.
# (2s+1)^2 - 4s(s+1) = 1 for every s.
assert [x-y for x,y in zip(polymul([1,2],[1,2]),[0,4,4])]==[1,0,0]
for h in range(1,100):
    p=F(comb(h-1,h//2),2**(h-1))
    assert p*p>=F(1,2*h)
print('strong_reply_budget_mu='+str(strong_mu))
print('strong_reply_budget_knowledge_plus_distance=514303/524288')
print('masked_majority_event_enumeration_h=1..7: PASS')
print('actual_inherited_gap_squared_lower=961/(1296 ln(2))>1')
print('actual_many_round_gap_lower>850')
print('MASKED_MAJORITY_OBSTRUCTION_CHECK: PASS')
# Direct Figure 3.2 composition with adaptive indexed extraction.
assert 2*80*48**2==368640
assert F(1,16)+F(1,2)+F(12,48)==F(13,16)<F(7,8)
assert F(1,2)+F(12,48)==F(3,4)
print('direct_NI_first_lhs_upper=13/16')
print('direct_NI_perfect_complete_first_lhs=3/4')
print('direct_NI_constant_before_Aquarter=368640')
print('DIRECT_NI_COORDINATE_CHECK: PASS')
# The coupling union bound is pointwise on all possible event triples.
for rejected0,rejected1,disagree in product([0,1],repeat=3):
    assert disagree<=rejected0+rejected1+(1-rejected0)*(1-rejected1)*disagree
assert first_slack_coefficient==F(1,2)>0
assert second_lhs_upper==F(9,16)<second_rhs_lower
print('unambiguous_coupling_boolean_states=8: PASS')
print('UNAMBIGUOUS_SNARG_PARAMETER_CHECK: PASS')

# An exact fixed-width alphabet encoding: empty -> 1, failure -> 0,
# and message m -> integer with binary spelling 1||m.
for C in range(0,10):
    values={0}
    for length in range(C+1):
        for word in range(2**length):
            code=2**length+word
            assert code.bit_length()<=C+1
            decoded_length=code.bit_length()-1
            decoded_word=code-2**decoded_length
            assert (decoded_length,decoded_word)==(length,word)
            assert code not in values
            values.add(code)
    assert values==set(range(2**(C+1)))
r=F(1,256)
theta=1-r/8
encoded_mu_upper=r/8+theta*r/8
encoded_delta_upper=1-r+r/8
assert encoded_mu_upper<=r/4
assert 2*encoded_mu_upper+encoded_delta_upper<=1-F(3,8)*r<1-r/4
assert 2*(1-r)**2/F(4)==(1-r)**2/F(2)
# ln 2 = 2 sum_j (1/3)^(2j+1)/(2j+1).
# Two exact terms plus a geometric upper bound on the remaining tail.
ln2_upper=F(2,3)+F(2,81)+F(2,5)*F(1,3**5)/(1-F(1,9))
assert ln2_upper==F(1123,1620)<F(25,36)
# New actual 7.1 minimum squared: [16(1-r)/(3 sqrt(18 ln2))]^2.
encoded_min_square_lower=F(16**2,9*18)*(1-r)**2/ln2_upper
assert encoded_min_square_lower>F(9,4)
assert F(17,12)**2>2
encoded_many_lower=F(1920)*(1-r)**2/(F(17,12)*F(25,36))
assert encoded_many_lower>1900
assert F(16**2,9*18)*(1-r)**2==F(7225,4608)
assert F(1920)*(1-r)**2==F(975375,512)
print('reply_symbol_bijection_C=0..9: PASS')
print('optimal_reply_encoding_budget=q_B*(C_B+1)')
print('encoded_reply_distance_plus_failure_upper='+str(2*encoded_mu_upper+encoded_delta_upper))
print('encoded_actual_constant_round_minimum>3/2')
print('encoded_actual_many_round_term>1900')
print('OPTIMAL_REPLY_ENCODING_CHECK: PASS')

# Uniform indexed setup: a single tagged function synchronizes both inversions.
joint_error=F(*c['indexed_ordinary_owf_joint_error'])
case_error=2*joint_error
mode_tail=F(*c['indexed_mode_distinguishing_tail'])
assert mode_tail+2*case_error==F(1,512)**2
pub_mu=F(*c['indexed_SH_completeness_tail'])+F(*c['indexed_adaptive_extraction_tail'])+case_error+F(1,512)
pub_delta=F(*c['indexed_SH_statistical_privacy'])
assert pub_mu==F(8193,1048576)
assert 2*pub_mu+pub_delta==F(16385,524288)<F(1,8)
assert (1-2*pub_mu-pub_delta)/2>F(7,16)>F(1,4)
assert F(3,4)**4<F(1,2)
# Posterior-bit distinguisher identity and Cauchy comparison on every
# 2-point distribution with denominator16 and every 3-point one with denominator8.
def compositions(total,parts):
    if parts==1:
        yield (total,)
    else:
        for x in range(total+1):
            for rest in compositions(total-x,parts-1):yield (x,)+rest
cases=0
for points,denom in [(2,16),(3,8)]:
    distributions=list(compositions(denom,points))
    for p0 in distributions:
        for p1 in distributions:
            sd=sum((abs(F(a-b,denom)) for a,b in zip(p0,p1)),F(0))/2
            advantage=sum((F(a-b,denom)*F(a,a+b) for a,b in zip(p0,p1) if a+b),F(0))
            triangular=sum((F((a-b)**2,denom*(a+b)) for a,b in zip(p0,p1) if a+b),F(0))/2
            assert advantage==triangular>=sd**2
            cases+=1
assert cases==2314
print('indexed_joint_inversion_case_error='+str(case_error))
print('indexed_posterior_identity_grid_cases='+str(cases))
print('indexed_public_honest_recovery_mu='+str(pub_mu))
print('indexed_public_recovery_2mu_plus_delta=16385/524288<1/8')
print('INDEXED_STANDARD_OWF_CHECK: PASS')

# Exact entropy-rate refinement. The universal entropy inequalities are proved
# analytically; this checks their parameter substitution and inherited margins.
entropy_eps=F(*c['entropy_budget_margin'])
entropy_beta=entropy_eps**2/c['entropy_beta_divisor']
assert entropy_beta==F(1,16384)
entropy_mu=entropy_beta/8+(1-entropy_beta/8)*(entropy_beta/8)
entropy_delta=1-7*entropy_beta/4
entropy_sum_upper=1-5*entropy_beta/4
assert 2*entropy_mu+entropy_delta<=entropy_sum_upper<1-entropy_beta
assert entropy_sum_upper==F(65531,65536)
assert 1-entropy_beta==F(65532,65536)
# H(eps^2/64) <= (eps^2+eps)/16 <= eps/8 is an analytic
# bound obtained from ln(2)>=1/2 and ln u<=u-1.
for eps_check in [F(1),F(1,2),F(1,16),F(1,100),F(1,10**6)]:
    assert (eps_check**2+eps_check)/16<=eps_check/8
# Oracle-query counts are at least1 on hard lengths.
# (m+1)^2 >=4m and m>=1 imply (m+1)^2/sqrt(m)>=4 and
# (m+1)/m^(1/4)>=2. The first identity is universal.
assert [x-y for x,y in zip([1,2,1],[0,4,0])]==[1,-2,1]
entropy_a=(1-entropy_eps)/3
assert entropy_a==F(5,16)
assert 16*entropy_a==5>4  # constant-round WI term >sqrt(5)>2
many_fourth=F(11520**4)*4*entropy_a
assert many_fourth>12000**4
assert F(many_fourth,12000**4)==F(414720,390625)
print('entropy_rate_beta=1/16384')
print('entropy_rate_2mu_plus_delta_upper=65531/65536<65532/65536')
print('entropy_actual_constant_round_term>sqrt(5)>2')
print('entropy_actual_many_round_fourth_ratio=414720/390625>1')
print('entropy_actual_many_round_term>12000')
print('ENTROPY_REPLY_BUDGET_CHECK: PASS')

# Coordinate composition with a possibly shrinking input knowledge gap.
gap_Q=c['gap_coordinate_Q_multiplier']
gap_Q_upper=c['gap_coordinate_Q_upper']
gap_eps_divisor=c['gap_coordinate_epsilon_divisor']
gap_alpha_divisor=c['gap_coordinate_alpha_divisor']
assert gap_Q_upper==gap_Q+1
# Cancelling positive g, LHS <=1-g/4, RHS=1-g/16.
gap_first_deficit=F(1,2)-F(1,gap_alpha_divisor)-F(12,gap_Q)
assert gap_first_deficit==F(1,4)>F(1,gap_eps_divisor)
assert gap_first_deficit-F(1,gap_eps_divisor)==F(3,16)
# q=8(q_C+1), Q<=97k/g; the square-root WI coefficient is sqrt(3).
gap_second_integer=80*8*gap_Q_upper**2
assert gap_second_integer==6021760
assert F(1,16)+F(1,2)==F(9,16)<F(15,16)
# Universal coefficient identity: four times the positive t-exponent margin.
assert [4*x for x in [F(1,4),-F(1),-F(3),-F(2)]]==[1,-4,-12,-8]
# Exponent cancellation with T >=(a+3d+2h+c/4+1)/beta.
# Ordered monomials a,d,h,c,constant: P-(P+1)=-1.
assert [x-y for x,y in zip([F(1),F(3),F(2),F(1,4),F(0)],
                           [F(1),F(3),F(2),F(1,4),F(1)])]==[0,0,0,0,-1]
print('gap_coordinate_first_deficit=1/4>1/16')
print('gap_coordinate_second_coefficient=6021760*sqrt(3)')
print('gap_coordinate_condition=gamma>4b+12e+8u')
print('gap_coordinate_final_2mu_plus_WI<9/16<15/16')
print('GAP_SENSITIVE_COORDINATE_CHECK: PASS')

# Independent finite checks for the random-covering sharpness proof.
# Binomial mode gives choose(n,k) >= 2^(n H_2(k/n))/(n+1).
# The following is exactly the same inequality after clearing logarithms.
import math,itertools
sharp_type_cases=0
for ntype in range(1,c['entropy_typeclass_check_max_n']+1):
    for ktype in range(ntype+1):
        assert math.comb(ntype,ktype)*ktype**ktype*(ntype-ktype)**(ntype-ktype)*(ntype+1)>=ntype**ntype
        sharp_type_cases+=1
assert sharp_type_cases==2144
cover_bits=c['entropy_cover_check_bits']
cover_radius=c['entropy_cover_check_radius']
cover_words=c['entropy_cover_check_codewords']
cover_alphabet=2**cover_bits
ball=sum(math.comb(cover_bits,j) for j in range(cover_radius+1))
uncovered_sum=0
cover_book_cases=0
for book in itertools.product(range(cover_alphabet),repeat=cover_words):
    uncovered_sum+=sum(all((word^center).bit_count()>cover_radius for center in book) for word in range(cover_alphabet))
    cover_book_cases+=1
uncovered_average=F(uncovered_sum,cover_book_cases*cover_alphabet)
assert uncovered_average==(1-F(ball,cover_alphabet))**cover_words==F(121,256)
print('entropy_sharp_typeclass_cases=2144')
print('entropy_sharp_covering_codebooks=256')
print('entropy_sharp_average_uncovered=121/256')
print('ENTROPY_RATE_AND_SHARPNESS_CHECK: PASS')

# Adaptive setup-query hybrid bound: exact two-query toy family.
# This finite audit supplements, rather than replaces, the arbitrary-q proof.
audit_den=c['adaptive_query_probability_denominator']
audit_keys=c['adaptive_query_key_count']
assert audit_den==2 and audit_keys==2
audit_grid=[F(i,audit_den) for i in range(audit_den+1)]
audit_cases=0
for probs in itertools.product(audit_grid,repeat=4):
    p0,p1=probs[:2],probs[2:]
    disagree=[p0[j]*(1-p1[j])+(1-p0[j])*p1[j] for j in range(audit_keys)]
    for first in range(audit_keys):
        for next_map in itertools.product(range(audit_keys),repeat=2):
            views=[]
            for source in [p0,p1]:
                law={}
                for reply1,reply2 in itertools.product(range(2),repeat=2):
                    first_mass=source[first] if reply1 else 1-source[first]
                    second=next_map[reply1]
                    second_mass=source[second] if reply2 else 1-source[second]
                    law[reply1,reply2]=first_mass*second_mass
                assert sum(law.values())==1
                views.append(law)
            distance=sum(abs(views[0][v]-views[1][v]) for v in views[0])/2
            second_marginal=[F(0) for _ in range(audit_keys)]
            second_marginal[next_map[0]]+=1-p0[first]
            second_marginal[next_map[1]]+=p0[first]
            bound=disagree[first]+sum(second_marginal[j]*disagree[j] for j in range(audit_keys))
            assert distance<=bound
            audit_cases+=1
assert audit_cases==648
assert F(1,2)-F(1,8)-F(1,8)==F(1,4)
print('adaptive_query_hybrid_toy_cases=648')
print('adaptive_query_required_test_gap>1/(4q)')
print('ADAPTIVE_CRS_QUERY_AUDIT: PASS')

# Root-query normalization: exhaustive finite counting, not a BARG model.
normalization_sets=0
for nbits in range(1,c['root_normalization_max_bits']+1):
    alphabet=2**nbits
    for subset_mask in range(2**alphabet):
        keys={key for key in range(alphabet) if (subset_mask>>key)&1}
        successes=sum(int(key in keys or hidden_w==0) for key in range(alphabet) for hidden_w in range(alphabet))
        exact=F(len(keys),alphabet)+(1-F(len(keys),alphabet))*F(1,alphabet)
        assert F(successes,alphabet**2)==exact
        assert exact<=F(len(keys)+1,alphabet)
        normalization_sets+=1
assert normalization_sets==276
assert F(2,3)-F(1,3)==F(1,3)
print('root_normalization_all_read_subsets=276')
print('root_nonadaptive_success<=(q+1)/2^n')
print('ROOT_QUERY_NORMALIZATION_SEPARATION: PASS')

# One-query adaptive indexed class with a raised knowledge threshold.
q_const=c['constant_indexed_queries']
Q_const=c['constant_indexed_Q']
delta_exp=c['constant_indexed_delta_exponent']
rho_exp=c['constant_indexed_rho_exponent']
tau_exp=c['constant_indexed_slack_exponent']
eta_const=F(*c['constant_indexed_eta'])
kappa_const=F(*c['constant_indexed_kappa_upper'])
eps_const=F(*c['constant_indexed_epsilon'])
assert q_const==1 and Q_const==96 and delta_exp%2==0
mu_const=1-eta_const+kappa_const
assert mu_const==F(9,32)
first_const=F(1,16)+eta_const+F(12,Q_const)
term_const=F(80*q_const*Q_const**2,2**(delta_exp//2))
second_const=2*mu_const+term_const
assert first_const==F(15,16)<1-eps_const==F(31,32)
assert term_const==F(45,128)
assert second_const==F(117,128)<1-eps_const==F(124,128)
assert 1-eps_const-first_const==F(1,32)
assert 1-eps_const-second_const==F(7,128)
assert F(2,2**rho_exp)<F(1,2**tau_exp)**2
assert 3*F(1,2**tau_exp)<F(1,2**delta_exp)
assert 80*q_const*Q_const**2==45*2**14
print('constant_indexed_q=1,k=1,eta=3/4,delta=2^-42,rho<=2^-90')
print('constant_indexed_mu_upper=9/32')
print('constant_indexed_first_lhs<=15/16<31/32')
print('constant_indexed_WI_term=45/128')
print('constant_indexed_second_lhs<=117/128<124/128')
print('CONSTANT_QUERY_INDEXED_COMPOSITION: PASS')
