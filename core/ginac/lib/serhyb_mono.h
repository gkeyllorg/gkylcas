#pragma once
#include <vector>
#include <ginac/ginac.h>

// Serendipity-hybrid basis monomials: tensor product of p=1 tensor in
// configuration space and p=2 Serendipity in velocity space (the
// tensor-hybrid monomials with at most one squared velocity), in the
// tensor-hybrid order (basis-pre-calc-serhybrid.mac; dumped by
// calcSerHybMonoList).
GiNaC::lst serhyb_1x1v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_1x2v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_1x3v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_2x1v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_2x2v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_2x3v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_3x1v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_3x2v_p1(const std::vector<GiNaC::symbol> &vars);
GiNaC::lst serhyb_3x3v_p1(const std::vector<GiNaC::symbol> &vars);
