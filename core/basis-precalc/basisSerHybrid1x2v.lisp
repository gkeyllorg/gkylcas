;;; -*- Mode: LISP; package:maxima; syntax:common-lisp; -*- 
(in-package :maxima)
(DSKSETQ |$varsC| '((MLIST SIMP) $X)) 
(ADD2LNC '|$varsC| $VALUES) 
(DSKSETQ |$varsP| '((MLIST SIMP) $X $VX $VY)) 
(ADD2LNC '|$varsP| $VALUES) 
(DSKSETQ |$basisC|
         '((MLIST SIMP
            (53.
             #A((110.) BASE-CHAR
                . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/basis-precalc/basis-pre-calc-serhybrid.mac")
             SRC |$writeSerHybBasisToFile| 47.))
           ((MLIST SIMP
             (33.
              #A((83.) BASE-CHAR
                 . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
              SRC |$gsOrthoNorm| 31.))
            ((MEXPT SIMP) 2. ((RAT SIMP) -1. 2.))
            ((MTIMES SIMP) ((MEXPT SIMP) 2. ((RAT SIMP) -1. 2.))
             ((MEXPT SIMP) 3. ((RAT SIMP) 1. 2.)) $X)))) 
(ADD2LNC '|$basisC| $VALUES) 
(DSKSETQ |$basisP|
         '((MLIST SIMP
            (54.
             #A((110.) BASE-CHAR
                . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/basis-precalc/basis-pre-calc-serhybrid.mac")
             SRC |$writeSerHybBasisToFile| 47.))
           ((MLIST SIMP
             (33.
              #A((83.) BASE-CHAR
                 . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
              SRC |$gsOrthoNorm| 31.))
            ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.))
            ((MTIMES SIMP) ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.))
             ((MEXPT SIMP) 3. ((RAT SIMP) 1. 2.)) $X)
            ((MTIMES SIMP) ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.))
             ((MEXPT SIMP) 3. ((RAT SIMP) 1. 2.)) $VX)
            ((MTIMES SIMP) ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.))
             ((MEXPT SIMP) 3. ((RAT SIMP) 1. 2.)) $VY)
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.)) $VX $X)
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.)) $VY $X)
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.)) $VX $VY)
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 5. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((RAT SIMP) -1. 3.)
              ((MEXPT SIMP
                (74.
                 #A((83.) BASE-CHAR
                    . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                 SRC |$calcPowers| 74.))
               $VX 2.)))
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 5. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((RAT SIMP) -1. 3.)
              ((MEXPT SIMP
                (74.
                 #A((83.) BASE-CHAR
                    . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                 SRC |$calcPowers| 74.))
               $VY 2.)))
            ((MTIMES SIMP) ((MEXPT SIMP) 2. ((RAT SIMP) -3. 2.))
             ((MEXPT SIMP) 3. ((RAT SIMP) 3. 2.)) $VX $VY $X)
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 15. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $X)
              ((MTIMES SIMP)
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VX 2.)
               $X)))
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 15. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $VY)
              ((MTIMES SIMP)
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VX 2.)
               $VY)))
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 15. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $X)
              ((MTIMES SIMP)
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VY 2.)
               $X)))
            ((MTIMES SIMP) 3. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 15. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $VX)
              ((MTIMES SIMP) $VX
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VY 2.))))
            ((MTIMES SIMP) 9. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 5. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $VY $X)
              ((MTIMES SIMP)
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VX 2.)
               $VY $X)))
            ((MTIMES SIMP) 9. ((MEXPT SIMP) 2. ((RAT SIMP) -5. 2.))
             ((MEXPT SIMP) 5. ((RAT SIMP) 1. 2.))
             ((MPLUS SIMP) ((MTIMES SIMP) ((RAT SIMP) -1. 3.) $VX $X)
              ((MTIMES SIMP) $VX
               ((MEXPT SIMP
                 (74.
                  #A((83.) BASE-CHAR
                     . "/Users/junoravin/branches-gkeyll/kitp-dev-march/gkeyll/gkylcas/core/modal-basis.mac")
                  SRC |$calcPowers| 74.))
                $VY 2.)
               $X)))))) 
(ADD2LNC '|$basisP| $VALUES) 