# Referências

**Como foram verificadas.** A existência e o conteúdo usado vieram dos resultados de busca (resumos das páginas). A rede desta sessão bloqueia estes sites, então as páginas **não foram abertas diretamente**. Abra os links antes de citá-los em trabalho formal. As exceções são a página da NASA sobre o ensaio, conferida pelo autor do perfil, e a foto da NASA: arquivo e descrição foram obtidos na API de imagens da NASA.

| Instituição / autor | Título e link | O que foi usado |
|---|---|---|
| MIT OpenCourseWare, K. J. Bathe | [Finite Element Procedures for Solids and Structures, Lecture 3](https://ocw.mit.edu/courses/res-2-002-finite-element-procedures-for-solids-and-structures-spring-2010/resources/lecture-3/) | MEF baseado em deslocamentos |
| MIT OpenCourseWare | [2.092, notas de aula 3 (PDF)](https://ocw.mit.edu/courses/2-092-finite-element-analysis-of-solids-and-fluids-i-fall-2009/d44c7a907a0577610667821c3f6f98fb_MIT2_092F09_lec03.pdf) | Sistema KU = R (no slide, K u = F) |
| MIT OpenCourseWare | [3.11, Yield (PDF)](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/913c0305981479e7474e1a229f53d2d9_MIT3_11F99_yield.pdf) | Von Mises, energia de distorção, metais dúcteis |
| K. J. Bathe | *Finite Element Procedures*, 2ª ed., 2014, ISBN 9780979004957 | Livro de aprofundamento (não consultado diretamente) |
| Ansys | [Artificially high stresses](https://innovationspace.ansys.com/courses/courses/numerically-accurate-results/lessons/understanding-and-dealing-with-artificially-high-stresses-lesson-3/) | Tensão deriva da deformação e dos deslocamentos; singularidade |
| Ansys | [Assessing Stress Singularity](https://innovationspace.ansys.com/courses/courses/tips-and-tricks-for-structural-simulation-in-ansys-mechanical/lessons/assessing-stress-singularity/) | Canto vivo e convergência de malha |
| SOLIDWORKS | [Maximum von Mises Stress Criterion](https://help.solidworks.com/2025/English/SolidWorks/cworks/r_Maximum_von_Mises_Stress_Criterion.htm) | Critério para dúcteis; fator de segurança = limite / von Mises |
| SOLIDWORKS | [Assumptions of Linear Static Analysis](https://help.solidworks.com/2024/english/SolidWorks/cosmosxpresshelp/c_assumptions_of_linear_static_analysis.htm) | Linearidade, elasticidade e carga estática |
| SOLIDWORKS | [Fatigue Analysis](https://help.solidworks.com/2024/English/SolidWorks/cworks/c_Fatigue_Analysis.htm) | Estudo estático não prevê falha por fadiga |
| SOLIDWORKS | [Linearized Buckling Analysis](https://help.solidworks.com/2026/English/SolidWorks/cworks/c_Linearized_Buckling_Analysis.htm) | Flambagem é estudo próprio |
| Autodesk | [Get started with Inventor Nastran](https://www.autodesk.com/learn/ondemand/module/get-started-with-inventor-nastran/unit/1GrSf6IyvTTJkZtx3sHoMm) | Hipóteses da estática linear |
| Autodesk | [Inventor Nastran, resultados de tensão e deslocamento](https://knowledge.autodesk.com/support/inventor-nastran/learn-explore/caas/CloudHelp/cloudhelp/2020/ENU/NINCAD-QuickStart/files/GUID-0A5A8BA1-439D-4A80-90B5-C3FDD5AF8BEB-htm.html) | Tensão e deslocamento são resultados distintos |
| IIT Kharagpur | [Static Failure (PDF)](https://facweb.iitkgp.ac.in/~jeevanjyoti/teaching/dome/2025/notes/static_failure.pdf) | Dúctil × frágil; escoamento local |
| NASA | [Fracture Control 101 (PDF)](https://ntrs.nasa.gov/api/citations/20210017300/downloads/Fracture%20Control%20101_v8%20-%20public%20information.pptx.pdf) | Fratura e fadiga como avaliações próprias |
| ASME | [V&V 10](https://webstore.ansi.org/standards/asme/asme102019r2025) | Existência de um padrão de verificação e validação; só o escopo foi confirmado |
| NASA | [Artemis SLS Structural Testing Campaign](https://www.nasa.gov/centers-and-facilities/marshall/nasa-completes-artemis-space-launch-system-structural-testing-campaign/) | Slide 10: tanque de oxigênio líquido falhou na solda, como previsto (24/06/2020). **Página conferida pelo autor do perfil** |
| NASA / David Olive | [Engineers Break SLS Rocket Propellant Tank On Purpose](https://images.nasa.gov/details/MSFC_2020_XP_SLS_P_%20005_PD002-Test-Case-LOX_TTF-4697_2) | Foto do slide 10. Não sugere endosso da NASA |

**Cálculo próprio.** Todos os demais visuais vêm de `fonte/modelo.py` (gmsh + scikit-fem) e são desenhados por `fonte/soft.py` (PyVista) e `fonte/foto.py` (Mitsuba). E = 210 GPa e ν = 0,3 são os valores nominais usuais para aço estrutural (EN 1993-1-1), citados de conhecimento técnico, sem consulta à norma nesta pesquisa.
