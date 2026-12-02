"""Build the paper pages in papers/ from the list below.

Each page shows the title, authors, venue, abstract, a citation and links, and
carries the bibliographic <meta> tags Google Scholar reads (see
https://scholar.google.com/intl/en/scholar/inclusion.html). Scholar wants the
PDF in the same folder as the page and under 5 MB, so hosted PDFs live in
papers/ next to their pages.

Only host a PDF when its licence allows it: the publisher's version of a
CC BY paper, or an accepted manuscript the publisher lets authors post.

Run from the site root:  python tools/build_paper_pages.py
"""

import html
import os

SITE = "https://geojenks.github.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "papers")

BRISTOL = "https://research-information.bris.ac.uk/en/publications/"
CC_BY = '<a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 licence</a>'
IEEE_AAM_NOTE = ("The published version is © IEEE. The PDF here is the accepted manuscript, which the University of Bristol "
                 "released under the " + CC_BY + "; its images are compressed to make the file smaller. "
                 "The published version is on the publisher's page.")

PAPERS = [
    {
        "slug": "digitally-reintegrating-losses",
        "title": "Digitally Reintegrating Losses in Heritage Embroidery with Model-Independent Stitch Priors and Surface-Normal Verification",
        "authors": [("Jenkinson", "George P."), ("Aure Calvet", "Xavier")],
        "kind": "conference",
        "venue": "Eurographics Workshop on Graphics and Cultural Heritage (GCH 2026)",
        "venue_line": "Eurographics Workshop on Graphics and Cultural Heritage (GCH 2026). Editors R. Pintus and C. Bosch. The Eurographics Association, 2026.",
        "publisher": "The Eurographics Association",
        "date": "2026",
        "year": "2026",
        "doi": "10.2312/gch.20261012",
        "pdf": "gch20261012.pdf",
        "pdf_label": "Download PDF (3.9 MB)",
        "links": [
            ("Project page, code and demos", SITE + "/digitally-reintegrating-losses/"),
            ("Publisher's page (Eurographics Digital Library)", "https://doi.org/10.2312/gch.20261012"),
        ],
        "abstract": [
            "Embroidered heritage textiles commonly survive with losses: regions where thread has worn, broken, or been removed, leaving the ground fabric or earlier working exposed. Physical reintegration of such losses is slow, costly, and in many cases ethically precluded; yet a credible image of the intact object is valuable for conservation planning, interpretation, and public engagement. We present a workflow for digital reintegration of losses in embroidered textiles that is deliberately independent of any single generative model. Lightweight low-rank adapters (LoRAs) — small add-on modules used to teach an existing model a specific visual concept — are trained to encode individual stitch structures (satin stitch, French knot, and silk purl) from photographic crops of 17th-century English embroideries in the collection of The Holburne Museum, Bath, and are deployed on the inpainting or instruction-edit variants of four contemporary image-generation model families. Because a faithful fill should reproduce the craft surface structure of a stitch type rather than the exact thread positions of the lost original, we verify fills in surface-normal space (as maps of surface orientation, not colour): a monocular normal estimator (Marigold) fine-tuned on 11,813 PS normal map tiles of the same corpus converts each generated fill to a normal map, from which seven training-free surface descriptors are computed and compared using a difference score (Mahalanobis distance) to the descriptor cloud of real stitches of the prescribed type. On synthetic losses cut into intact held-out tiles, fills produced without the stitch LoRA drift steadily away from the real-stitch cloud as the loss grows, while fills produced with the LoRA remain close to the distribution of real embroidery at all scales, across all six model variants and all three stitch types evaluated. The workflow requires no architecture-specific components, runs end-to-end on a single consumer GPU, and is designed to be robust to the rapid churn of the underlying generative models.",
        ],
        "cite": "Jenkinson, G. P., &amp; Aure Calvet, X. (2026). Digitally Reintegrating Losses in Heritage Embroidery with Model-Independent Stitch Priors and Surface-Normal Verification. In <em>Eurographics Workshop on Graphics and Cultural Heritage</em>. The Eurographics Association. https://doi.org/10.2312/gch.20261012",
        "note": "© 2026 The Authors. Published by Eurographics, the European Association for Computer Graphics, as an open access article under the " + CC_BY + ". The PDF here is the published version, with its images compressed to make the file smaller; the text is unchanged. The full-resolution version is on the publisher's page.",
    },
    {
        "slug": "tactile-embroidery-reproduction",
        "title": "Tactile Embroidery Reproduction Exploiting Machine Vision for Visually Impaired Engagement",
        "authors": [("Jenkinson", "George P."), ("Samaroudi", "Myrsini"), ("Aure Calvet", "Xavier")],
        "kind": "conference",
        "venue": "Digital Heritage",
        "venue_line": "Digital Heritage 2025. The Eurographics Association, 2025.",
        "publisher": "The Eurographics Association",
        "isbn": "978-3-03868-277-6",
        "date": "2025",
        "year": "2025",
        "doi": "10.2312/dh.20253349",
        "pdf": "dh20253349.pdf",
        "pdf_label": "Download PDF (2 MB)",
        "links": [("Publisher's page (Eurographics Digital Library)", "https://doi.org/10.2312/dh.20253349")],
        "abstract": [
            "Best conservation practices for historic textiles such as their display behind glass and in low light conditions to prevent damage and deterioration create significant barriers for visually impaired audiences. Alternative sensory experiences, particularly tactile exploration, have proven essential for increasing engagement with historical and cultural objects for these visitors. Leveraging state-of-the-art machine vision approaches, we present a comprehensive workflow to generate machinable 3D models across multiple materials. We evaluate these reproductions with visually impaired participants using the replica experience framework, analysing preferences across material types, tactile features, and representation techniques. Our preliminary findings demonstrate that combining contextual audio guides with tactile objects significantly enhances understanding and engagement. Notably, providing multiple material versions of the same artefact better accommodates the diverse preferences and tactile sensitivities found within the visually impaired community, suggesting material diversity should be a key consideration in developing inclusive museum experiences.",
        ],
        "cite": "Jenkinson, G. P., Samaroudi, M., &amp; Aure Calvet, X. (2025). Tactile Embroidery Reproduction Exploiting Machine Vision for Visually Impaired Engagement. In <em>Digital Heritage 2025</em>. The Eurographics Association. https://doi.org/10.2312/dh.20253349",
        "note": "© 2025 The Authors. Published by Eurographics, the European Association for Computer Graphics, as an open access article under the " + CC_BY + ". The PDF here is the published version, with its images compressed to make the file smaller; the text is unchanged. The full-resolution version is on the publisher's page.",
    },
    {
        "slug": "coil-tac",
        "title": "Coil-Tac: Coiled Capacitor Mechanism With Liquid Metal for Tactile Sensing",
        "authors": [("Jenkinson", "George P."), ("Conn", "Andrew T."), ("Tzemanaki", "Antonia")],
        "kind": "journal",
        "venue": "IEEE Robotics and Automation Letters",
        "venue_line": "<em>IEEE Robotics and Automation Letters</em>, 10(5), 5194–5200, 2025.",
        "publisher": "IEEE",
        "volume": "10", "issue": "5", "firstpage": "5194", "lastpage": "5200",
        "issn": "2377-3766",
        "date": "2025/05",
        "year": "2025",
        "doi": "10.1109/LRA.2025.3558655",
        "pdf": "coil-tac.pdf",
        "pdf_label": "Download accepted manuscript (2.9 MB)",
        "links": [
            ("University of Bristol repository record", BRISTOL + "coil-tac-coiled-capacitor-mechanism-with-liquid-metal-for-tactile/"),
            ("Publisher's page (IEEE Xplore)", "https://doi.org/10.1109/LRA.2025.3558655"),
        ],
        "abstract": [
            "Exploiting the high conductivity and fluidity of liquid metal, Coil-Tac is a soft transduction mechanism based on measuring change in capacitance as a flowable liquid metal core moves within a conductive helical coil. Using finite difference methods, a model is derived that estimates the response of Coil-Tac with various coil pitches to within 0.0502 pF of our experimental results in the range of 0–2.5 pF, corresponding to a lateral liquid metal movement of up to 35 mm. The Coil-Tac mechanism is demonstrated to be capable of oscillatory tactile sensing at 5 Hz and touch location estimation when coupled to a soft interface. The mechanism coupled with the interface is sensitive enough to locate the centre of the contact to within 0.23 mm, and estimate the incident angle between the axis of the dome and a flat surface to within 0.53°.",
        ],
        "cite": "Jenkinson, G. P., Conn, A. T., &amp; Tzemanaki, A. (2025). Coil-Tac: Coiled Capacitor Mechanism With Liquid Metal for Tactile Sensing. <em>IEEE Robotics and Automation Letters</em>, 10(5), 5194–5200. https://doi.org/10.1109/LRA.2025.3558655",
        "note": IEEE_AAM_NOTE,
    },
    {
        "slug": "braille-tip",
        "title": "Braille-Tip: Structured Small-Footprint Tactile Sensor for High Acuity Dynamic Tactile Tasks",
        "authors": [("Jenkinson", "George P."), ("Conn", "Andrew T."), ("Tzemanaki", "Antonia")],
        "kind": "conference",
        "venue": "2024 10th IEEE RAS/EMBS International Conference for Biomedical Robotics and Biomechatronics (BioRob)",
        "venue_line": "2024 10th IEEE RAS/EMBS International Conference for Biomedical Robotics and Biomechatronics (BioRob), Heidelberg, 1611–1616, 2024.",
        "publisher": "IEEE",
        "firstpage": "1611", "lastpage": "1616",
        "date": "2024/09/01",
        "year": "2024",
        "doi": "10.1109/BioRob60516.2024.10719951",
        "pdf": "braille-tip.pdf",
        "pdf_label": "Download accepted manuscript (0.8 MB)",
        "links": [
            ("University of Bristol repository record", BRISTOL + "braille-tip-structured-small-footprint-tactile-sensor-for-high-ac/"),
            ("Publisher's page (IEEE Xplore)", "https://doi.org/10.1109/BioRob60516.2024.10719951"),
        ],
        "abstract": [
            "Visually impaired people who do not read Braille are excluded from engaging in situations where Braille options may suffice for their Braille-literate counterparts. Braille-tip is a compact soft tactile sensor (11 mm diameter) which can be mounted on a standard pen and is designed to dynamically assist with reading and learning Braille. Fluid channels are used to transmit tactile information from 19 soft taxel membranes to a single camera. A Braille-tip prototype is fabricated using silicone elastomer and tubing. Its sensory response is calibrated to successfully detect 52 raised Braille dots on embossed cardboard, and its functionality is demonstrated by reading Braille aloud, with an 84.5% success rate when operated by hand. The compact size and dense layout of taxels over the sensor membrane means that it makes a good candidate for general high acuity, low-force tasks and demonstrates the possibility of incorporating it into items for everyday life.",
        ],
        "cite": "Jenkinson, G. P., Conn, A. T., &amp; Tzemanaki, A. (2024). Braille-Tip: Structured Small-Footprint Tactile Sensor for High Acuity Dynamic Tactile Tasks. In <em>2024 10th IEEE RAS/EMBS International Conference for Biomedical Robotics and Biomechatronics (BioRob)</em> (pp. 1611–1616). IEEE. https://doi.org/10.1109/BioRob60516.2024.10719951",
        "note": IEEE_AAM_NOTE,
    },
    {
        "slug": "iris",
        "title": "A robotIc Radial palpatIon mechaniSm for breast examination (IRIS)",
        "authors": [("Jenkinson", "George P."), ("Tiemann", "Karl"), ("Papathanasiou", "Angeliki"), ("Bewley", "Jonny"), ("Conn", "Andrew T."), ("Tzemanaki", "Antonia")],
        "kind": "conference",
        "venue": "2023 32nd IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)",
        "venue_line": "2023 32nd IEEE International Conference on Robot and Human Interactive Communication (RO-MAN), Busan, 337–342, 2023.",
        "publisher": "IEEE",
        "firstpage": "337", "lastpage": "342",
        "date": "2023/08/28",
        "year": "2023",
        "doi": "10.1109/RO-MAN57019.2023.10309324",
        "pdf": "iris.pdf",
        "pdf_label": "Download accepted manuscript (2 MB)",
        "links": [
            ("University of Bristol repository record", BRISTOL + "a-robotic-radial-palpation-mechanism-for-breast-examination-iris/"),
            ("Publisher's page (IEEE Xplore)", "https://doi.org/10.1109/RO-MAN57019.2023.10309324"),
        ],
        "abstract": [
            "In this paper we present IRIS, a manipulator that is capable of applying contact forces when interacting with an object/stimulus, in increments in the order of mN up to 6 N at 5 radial locations simultaneously. IRIS is based upon the contractual mechanism of its namesake: the iris diaphragm often found in cameras. Complete coverage of the surface of a realistic breast phantom is demonstrated using this contractual mechanism combined with control over the angle of incidence between the sensors and the stimulus using sim-to-real concepts. A significant amount of the complexity in control is outsourced to the morphology and compliance of the mechanism. The manipulator demonstrates the technological feasibility of a robotic clinical breast examination.",
        ],
        "cite": "Jenkinson, G. P., Tiemann, K., Papathanasiou, A., Bewley, J., Conn, A. T., &amp; Tzemanaki, A. (2023). A robotIc Radial palpatIon mechaniSm for breast examination (IRIS). In <em>2023 32nd IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)</em> (pp. 337–342). IEEE. https://doi.org/10.1109/RO-MAN57019.2023.10309324",
        "note": IEEE_AAM_NOTE,
    },
    {
        "slug": "acceptability-robotic-breast-examination",
        "title": "Acceptability of Automated Robotic Clinical Breast Examination: Survey Study",
        "authors": [("Jenkinson", "George P."), ("Houghton", "Natasha"), ("van Zalk", "Nejra"), ("Waller", "Jo"), ("Bello", "Fernando"), ("Tzemanaki", "Antonia")],
        "equal": "George P. Jenkinson and Natasha Houghton contributed equally.",
        "kind": "journal",
        "venue": "Journal of Participatory Medicine",
        "venue_line": "<em>Journal of Participatory Medicine</em>, 15, e42704, 2023.",
        "publisher": "JMIR Publications",
        "volume": "15", "firstpage": "e42704",
        "issn": "2152-7202",
        "date": "2023/04/03",
        "year": "2023",
        "doi": "10.2196/42704",
        "pdf": "jopm-e42704.pdf",
        "pdf_label": "Download PDF (0.5 MB)",
        "links": [("Publisher's page (Journal of Participatory Medicine)", "https://doi.org/10.2196/42704")],
        "abstract": [
            "<strong>Background:</strong> In the United Kingdom, women aged 50 to 70 years are invited to undergo mammography. However, 10% of invasive breast cancers occur in women aged ≤45 years, representing an unmet need for young women. Identifying a suitable screening modality for this population is challenging; mammography is insufficiently sensitive, whereas alternative diagnostic methods are invasive or costly. Robotic clinical breast examination (R-CBE)—using soft robotic technology and machine learning for fully automated clinical breast examination—is a theoretically promising screening modality with early prototypes under development. Understanding the perspectives of potential users and partnering with patients in the design process from the outset is essential for ensuring the patient-centered design and implementation of this technology.",
            "<strong>Objective:</strong> This study investigated the attitudes and perspectives of women regarding the use of soft robotics and intelligent systems in breast cancer screening. It aimed to determine whether such technology is theoretically acceptable to potential users and identify aspects of the technology and implementation system that are priorities for patients, allowing these to be integrated into technology design.",
            "<strong>Methods:</strong> This study used a mixed methods design. We conducted a 30-minute web-based survey with 155 women in the United Kingdom. The survey comprised an overview of the proposed concept followed by 5 open-ended questions and 17 closed questions. Respondents were recruited through a web-based survey linked to the Cancer Research United Kingdom patient involvement opportunities web page and distributed through research networks’ mailing lists. Qualitative data generated via the open-ended questions were analyzed using thematic analysis. Quantitative data were analyzed using 2-sample Kolmogorov-Smirnov tests, 1-tailed t tests, and Pearson coefficients.",
            "<strong>Results:</strong> Most respondents (143/155, 92.3%) indicated that they would definitely or probably use R-CBE, with 82.6% (128/155) willing to be examined for up to 15 minutes. The most popular location for R-CBE was at a primary care setting, whereas the most accepted method for receiving the results was an on-screen display (with an option to print information) immediately after the examination. Thematic analysis of free-text responses identified the following 7 themes: women perceive that R-CBE has the potential to address limitations in current screening services; R-CBE may facilitate increased user choice and autonomy; ethical motivations for supporting R-CBE development; accuracy (and users’ perceptions of accuracy) is essential; results management with clear communication is a priority for users; device usability is important; and integration with health services is key.",
            "<strong>Conclusions:</strong> There is a high potential for the acceptance of R-CBE in its target user group and a high concordance between user expectations and technological feasibility. Early patient participation in the design process allowed the authors to identify key development priorities for ensuring that this new technology meets the needs of users. Ongoing patient and public involvement at each development stage is essential.",
        ],
        "cite": "Jenkinson, G. P., Houghton, N., van Zalk, N., Waller, J., Bello, F., &amp; Tzemanaki, A. (2023). Acceptability of Automated Robotic Clinical Breast Examination: Survey Study. <em>Journal of Participatory Medicine</em>, 15, e42704. https://doi.org/10.2196/42704",
        "note": "© The Authors. Originally published in the Journal of Participatory Medicine, an open access article under the " + CC_BY + ". The PDF here is the published version.",
    },
    {
        "slug": "espress0",
        "title": "ESPRESS.0: Eustachian Tube-Inspired Tactile Sensor Exploiting Pneumatics for Range Extension and SenSitivity Tuning",
        "authors": [("Jenkinson", "George P."), ("Conn", "Andrew T."), ("Tzemanaki", "Antonia")],
        "kind": "journal",
        "venue": "Sensors",
        "venue_line": "<em>Sensors</em>, 23(2), 567, 2023.",
        "publisher": "MDPI",
        "volume": "23", "issue": "2", "firstpage": "567",
        "issn": "1424-8220",
        "date": "2023/01/04",
        "year": "2023",
        "doi": "10.3390/s23020567",
        "pdf": "s23020567.pdf",
        "pdf_label": "Download PDF (3 MB)",
        "links": [("Publisher's page (MDPI)", "https://doi.org/10.3390/s23020567")],
        "abstract": [
            "Optimising the sensitivity of a tactile sensor to a specific range of stimuli magnitude usually compromises the sensor’s widespread usage. This paper presents a novel soft tactile sensor capable of dynamically tuning its stiffness for enhanced sensitivity across a range of applied forces, taking inspiration from the Eustachian tube in the mammalian ear. The sensor exploits an adjustable pneumatic back pressure to control the effective stiffness of its 20 mm diameter elastomer interface. An internally translocated fluid is coupled to the membrane and optically tracked to measure physical interactions at the interface. The sensor can be actuated by pneumatic pressure to dynamically adjust its stiffness. It is demonstrated to detect forces as small as 0.012 N, and to be sensitive to a difference of 0.006 N in the force range of 35 to 40 N. The sensor is demonstrated to be capable of detecting tactile cues on the surface of objects in the sub-millimetre scale. It is able to adapt its compliance to increase its ability for distinguishing between stimuli with similar stiffnesses (0.181 N/mm difference) over a large range (0.1 to 1.1 N/mm) from only a 0.6 mm deep palpation. The sensor is intended to interact comfortably with skin, and the feasibility of its use in palpating tissue in search of hard inclusions is demonstrated by locating and estimating the size of a synthetic hard node embedded 20 mm deep in a soft silicone sample. The results suggest that the sensor is a good candidate for tactile tasks involving unpredictable or unknown stimuli.",
        ],
        "cite": "Jenkinson, G. P., Conn, A. T., &amp; Tzemanaki, A. (2023). ESPRESS.0: Eustachian Tube-Inspired Tactile Sensor Exploiting Pneumatics for Range Extension and SenSitivity Tuning. <em>Sensors</em>, 23(2), 567. https://doi.org/10.3390/s23020567",
        "note": "© 2023 The Authors. Licensee MDPI, Basel, Switzerland. An open access article under the " + CC_BY + ". The PDF here is the published version, with its images compressed to make the file smaller; the text is unchanged. The full-resolution version is on the publisher's page.",
    },
    {
        "slug": "tetraflex",
        "title": "Tetraflex: A Multigait Soft Robot for Object Transportation in Confined Environments",
        "authors": [("Wharton", "Peter"), ("You", "Tsam Lung"), ("Jenkinson", "George P."), ("Diteesawat", "Richard Suphapol"), ("Le", "Nguyen Hao"), ("Hall", "Edith-Clare"), ("Garrad", "Martin"), ("Conn", "Andrew T."), ("Rossiter", "Jonathan")],
        "equal": "Peter Wharton and Tsam Lung You contributed equally.",
        "kind": "journal",
        "venue": "IEEE Robotics and Automation Letters",
        "venue_line": "<em>IEEE Robotics and Automation Letters</em>, 8(8), 5007–5014, 2023.",
        "publisher": "IEEE",
        "volume": "8", "issue": "8", "firstpage": "5007", "lastpage": "5014",
        "issn": "2377-3766",
        "date": "2023/08",
        "year": "2023",
        "doi": "10.1109/LRA.2023.3290409",
        "links": [
            ("University of Bristol repository record", BRISTOL + "tetraflex-a-multigait-soft-robot-for-object-transportation-in-con/"),
            ("Publisher's page (IEEE Xplore)", "https://doi.org/10.1109/LRA.2023.3290409"),
        ],
        "abstract": [
            "Unstructured environments call for versatile robots with adaptable morphology that can perform multiple goal-directed actions including locomotion in confined spaces, environmental mapping, object retrieval and object manipulation. In response to these challenges, we present the Polyflex design concept for fabrication of modular, soft truss robots and demonstrate its varied capabilities in a tetrahedral robot (Tetraflex). Tetraflex is composed of six pneumatically actuated bellows joined at four points by rigid nodes. By extending or contracting the bellows, Tetraflex is capable of large size and shape change, and rolling, crawling and bounding gaits. Furthermore, Tetraflex is able to roll onto and engulf objects then subsequently transport them with the crawling gait. The rolling gait discretises Tetraflex’s locomotion into predictable steps on a triangular grid, simplifying odometry and allowing the use of path planning to attain a desired position. The size of rolling step can be changed at any time by dynamically varying the size of the robot. The crawling and bounding gaits enable Tetraflex to move in smaller incremental steps or through narrow passages (80 mm wide). The maximum speed was attained with a bounding locomotion gait at 19.6 mm/s (0.15 body lengths per second, or BL/s). Rolling locomotion attained between 15.6 and 19.4 mm/s (0.12–0.15 BL/s), and crawling 7.8 mm/s (0.06 BL/s). The rolling gait was the most accurate gait, achieving 2.3% linear deviation. The flexibility and versatility of Tetraflex in morphology, locomotion and object transportation demonstrates its suitability for deployment in a wide range of environments and for applications including surveying, search and rescue, and remote sample collection.",
        ],
        "cite": "Wharton, P., You, T. L., Jenkinson, G. P., Diteesawat, R. S., Le, N. H., Hall, E.-C., Garrad, M., Conn, A. T., &amp; Rossiter, J. (2023). Tetraflex: A Multigait Soft Robot for Object Transportation in Confined Environments. <em>IEEE Robotics and Automation Letters</em>, 8(8), 5007–5014. https://doi.org/10.1109/LRA.2023.3290409",
        "note": "The published version is © IEEE.",
    },
    {
        "slug": "optical-tactile-lump-detection",
        "title": "Optical-Tactile Sensor for Lump Detection Using Pneumatic Control",
        "authors": [("Bewley", "Jonathan"), ("Jenkinson", "George P."), ("Tzemanaki", "Antonia")],
        "kind": "journal",
        "venue": "Frontiers in Robotics and AI",
        "venue_line": "<em>Frontiers in Robotics and AI</em>, 8, 672315, 2021.",
        "publisher": "Frontiers Media",
        "volume": "8", "firstpage": "672315",
        "issn": "2296-9144",
        "date": "2021/07/01",
        "year": "2021",
        "doi": "10.3389/frobt.2021.672315",
        "pdf": "frobt-08-672315.pdf",
        "pdf_label": "Download PDF (3.4 MB)",
        "links": [("Publisher's page (Frontiers)", "https://doi.org/10.3389/frobt.2021.672315")],
        "abstract": [
            "Soft tactile sensors are an attractive solution when robotic systems must interact with delicate objects in unstructured and obscured environments, such as most medical robotics applications. The soft nature of such a system increases both comfort and safety, while the addition of simultaneous soft active actuation provides additional features and can also improve the sensing range. This paper presents the development of a compact soft tactile sensor which is able to measure the profile of objects and, through an integrated pneumatic system, actuate and change the effective stiffness of its tactile contact surface. We report experimental results which demonstrate the sensor’s ability to detect lumps on the surface of objects or embedded within a silicone matrix. These results show the potential of this approach as a versatile method of tactile sensing with potential application in medical diagnosis.",
        ],
        "cite": "Bewley, J., Jenkinson, G. P., &amp; Tzemanaki, A. (2021). Optical-Tactile Sensor for Lump Detection Using Pneumatic Control. <em>Frontiers in Robotics and AI</em>, 8, 672315. https://doi.org/10.3389/frobt.2021.672315",
        "note": "© 2021 The Authors. An open access article under the " + CC_BY + ". The PDF here is the published version.",
    },
    {
        "slug": "spider",
        "title": "SPIDER: a Bioinspired Swarm Algorithm for Adaptive Risk-Taking",
        "authors": [("Hunt", "Edmund R."), ("Jenkinson", "George"), ("Wilsher", "Michael"), ("Dettmann", "Carl P."), ("Hauert", "Sabine")],
        "equal": "Edmund R. Hunt and George Jenkinson contributed equally.",
        "kind": "conference",
        "venue": "The 2020 Conference on Artificial Life (ALIFE 2020)",
        "venue_line": "The 2020 Conference on Artificial Life (ALIFE 2020), 44–51. MIT Press, 2020.",
        "publisher": "MIT Press",
        "firstpage": "44", "lastpage": "51",
        "date": "2020",
        "year": "2020",
        "doi": "10.1162/isal_a_00279",
        "pdf": "spider.pdf",
        "pdf_label": "Download PDF (0.7 MB)",
        "links": [("Publisher's page (MIT Press)", "https://doi.org/10.1162/isal_a_00279")],
        "abstract": [
            "Robot swarms can solve tasks that are impossible or too hazardous for single robots. For example, following a nuclear radiation leak, a user may wish to establish a distributed communication chain that partly extends into the most dangerous areas to gather new information. The challenge is to create long chains while maintaining chain connectivity (‘connected reach’), where those at the distant end of the chain are more likely to be disconnected. Here we take the concept of dynamic ‘boldness’ levels from animal behavior (Stegodyphus social spiders) to explore such risky environments in a way that adapts to the size of the group. Boldness is implemented as a continuous variable associated with the risk appetite of individuals to explore regions more distant from a central base. We present a decentralized mechanism for robots, based on the frequency of their social interactions, to adaptively take on ‘bold’ and ‘shy’ behaviors. Using this new bioinspired algorithm, which we call SPIDER, swarms are shown to adapt rapidly to the loss of bold individuals by regenerating a suitable shy–bold distribution, with fewer bolder individuals in smaller groups. This allows them to dynamically trade-off the benefits and costs of long chains (information retrieval versus loss of robots) and demonstrates the particular advantage of this approach in hazardous or adversarial environments.",
        ],
        "cite": "Hunt, E. R., Jenkinson, G., Wilsher, M., Dettmann, C. P., &amp; Hauert, S. (2020). SPIDER: a Bioinspired Swarm Algorithm for Adaptive Risk-Taking. In <em>The 2020 Conference on Artificial Life</em> (pp. 44–51). MIT Press. https://doi.org/10.1162/isal_a_00279",
        "note": "© 2020 The Authors. Published by MIT Press, open access under the " + CC_BY + ". The PDF here is the published version.",
    },
    {
        "slug": "pressure-controlled-membrane",
        "title": "A Pressure Controlled Membrane Mechanism for Optimising Haptic Sensing",
        "authors": [("Jenkinson", "George P."), ("Conn", "Andrew T."), ("Tzemanaki", "Antonia")],
        "kind": "conference",
        "venue": "Towards Autonomous Robotic Systems (TAROS 2020)",
        "venue_line": "Towards Autonomous Robotic Systems (TAROS 2020), Lecture Notes in Computer Science 12228, 299–303. Springer, 2020.",
        "publisher": "Springer",
        "series": "Lecture Notes in Computer Science",
        "firstpage": "299", "lastpage": "303",
        "isbn": "978-3-030-63486-5",
        "date": "2020/12/03",
        "year": "2020",
        "doi": "10.1007/978-3-030-63486-5_31",
        "pdf": "pressure-controlled-membrane.pdf",
        "pdf_label": "Download accepted manuscript (0.5 MB)",
        "links": [
            ("University of Bristol repository record", BRISTOL + "a-pressure-controlled-membrane-mechanism-for-optimising-haptic-se/"),
            ("Publisher's page (Springer)", "https://doi.org/10.1007/978-3-030-63486-5_31"),
        ],
        "abstract": [
            "Active-passive robotic sensors adjust their stiffness ad-hoc as is appropriate for a task. In situations where the sensor is to operate in an unpredictable environment, or where the sensor is required to work with high sensitivity over a large stiffness range, it is beneficial for the sensor to maintain a high level of sensitivity over its entire operational range. This paper presents the theoretical model for a pneumatically controlled haptic sensor which maintains optimal sensitivity over a large range of force input values.",
        ],
        "cite": "Jenkinson, G. P., Conn, A. T., &amp; Tzemanaki, A. (2020). A Pressure Controlled Membrane Mechanism for Optimising Haptic Sensing. In <em>Towards Autonomous Robotic Systems (TAROS 2020)</em>, Lecture Notes in Computer Science 12228 (pp. 299–303). Springer. https://doi.org/10.1007/978-3-030-63486-5_31",
        "note": "The PDF here is the accepted manuscript of a paper published in Towards Autonomous Robotic Systems (TAROS 2020), Lecture Notes in Computer Science 12228, © Springer Nature Switzerland AG 2020. The final authenticated version is available online at <a href=\"https://doi.org/10.1007/978-3-030-63486-5_31\">https://doi.org/10.1007/978-3-030-63486-5_31</a>.",
    },
    {
        "slug": "newton-natural-philosopher",
        "title": "Newton the Natural Philosopher: Does Newtonian Physics carry Newton’s God?",
        "authors": [("Jenkinson", "George")],
        "kind": "journal",
        "venue": "AUC Undergraduate Journal of Liberal Arts & Sciences",
        "venue_line": "<em>AUC Undergraduate Journal of Liberal Arts &amp; Sciences</em>, Open Issue, 5, 56–65, 2016.",
        "publisher": "Amsterdam University College",
        "volume": "5", "firstpage": "56", "lastpage": "65",
        "date": "2016",
        "year": "2016",
        "pdf": "newton.pdf",
        "pdf_label": "Download PDF (0.1 MB)",
        "links": [("Full journal issue (AUC)", "https://aucsa.nl/wp-content/uploads/2015/11/Overrideauc-journal-open-issue-vol.-5.pdf")],
        "abstract": [
            "Newton’s philosophy and worldview can be seen as fundamentally different from those of Pierre-Simon Laplace, Albert Einstein, and Stephen Hawking, through a comparison of their understanding of God. An analysis of the historical context is conducive to the conjecture that Newton would be able to adapt to a contemporary setting and excel as a scholar. I argue that it is possible to separate Newton’s maths and science from his other work, insofar as his method can be abstracted from its original context. Furthermore, that this separation was made contributed to the birth of physics as a discipline in its own right, giving credence to the idea of Newton as the founder of physics. I show that it is not necessary to maintain Newton’s world view in order to understand his theories, nor was it necessary for Newton himself to hold his views in order to arrive at his non-theological conclusions. Whilst his theology may not be admissible in the scientific climate of today, his tenacity, inquisitive nature, and thorough logical approach would place him at the forefront of any modern scholastic field.",
        ],
        "cite": "Jenkinson, G. (2016). Newton the Natural Philosopher: Does Newtonian Physics carry Newton’s God? <em>AUC Undergraduate Journal of Liberal Arts &amp; Sciences</em>, Open Issue, 5, 56–65.",
        "note": "An undergraduate essay. The PDF here is the essay's pages from the journal issue.",
    },
]


def esc(s):
    return html.escape(s, quote=True)


def meta(name, content):
    return '  <meta name="%s" content="%s">' % (name, esc(content))


def display_name(family, given):
    return "%s %s" % (given, family)


def build(p):
    url = "%s/papers/%s.html" % (SITE, p["slug"])
    names = ", ".join(display_name(f, g) for f, g in p["authors"])
    short_authors = ", ".join("%s %s" % (f, "".join(w[0] for w in g.replace("-", " ").split())) for f, g in p["authors"])

    tags = [meta("citation_title", p["title"])]
    tags += [meta("citation_author", "%s, %s" % (f, g)) for f, g in p["authors"]]
    tags.append(meta("citation_publication_date", p["date"]))
    if p["kind"] == "journal":
        tags.append(meta("citation_journal_title", p["venue"]))
    else:
        tags.append(meta("citation_conference_title", p["venue"]))
    for key, name in [("volume", "citation_volume"), ("issue", "citation_issue"),
                      ("firstpage", "citation_firstpage"), ("lastpage", "citation_lastpage"),
                      ("issn", "citation_issn"), ("isbn", "citation_isbn"),
                      ("series", "citation_series_title")]:
        if p.get(key):
            tags.append(meta(name, p[key]))
    tags.append(meta("citation_publisher", p["publisher"]))
    if p.get("doi"):
        tags.append(meta("citation_doi", p["doi"]))
    tags.append(meta("citation_language", "en"))
    tags.append(meta("citation_abstract_html_url", url))
    if p.get("pdf"):
        tags.append(meta("citation_pdf_url", "%s/papers/%s" % (SITE, p["pdf"])))

    desc = "%s. %s. %s, %s." % (short_authors, p["title"], p["venue"], p["year"])
    if p.get("doi"):
        desc += " DOI %s." % p["doi"]
    if p.get("pdf"):
        desc += " Open access PDF."

    actions = []
    if p.get("pdf"):
        actions.append('      <a class="primary" href="%s">%s</a>' % (esc(p["pdf"]), esc(p["pdf_label"])))
    for label, href in p["links"]:
        actions.append('      <a href="%s">%s</a>' % (esc(href), esc(label)))

    equal = '\n    <p class="small">%s</p>' % esc(p["equal"]) if p.get("equal") else ""
    doi_line = ('<br>\n      DOI: <a href="https://doi.org/%s">%s</a>' % (p["doi"], p["doi"])) if p.get("doi") else ""
    abstract = "\n".join("    <p>%s</p>" % para for para in p["abstract"])

    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Built by tools/build_paper_pages.py: edit that script, not this file. -->
  <title>{title} — George Jenkinson</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">

  <!-- Bibliographic tags read by Google Scholar -->
{tags}

  <link rel="stylesheet" href="../style.css">
  <link rel="stylesheet" href="paper.css">
  <link rel="stylesheet" href="../a11y.css">
  <script src="../a11y.js"></script>
</head>
<body>

  <header class="page-header">
    <a href="../index.html">← George Jenkinson</a>
    <span class="sep">/</span>
    <a href="../publications.html">Publications</a>
  </header>

  <main class="paper">

    <h1>{title}</h1>
    <p class="authors">{names}</p>{equal}
    <p class="venue">{venue_line}{doi_line}</p>

    <div class="actions">
{actions}
    </div>

    <h2>Abstract</h2>
{abstract}

    <h2>How to cite</h2>
    <p class="cite">{cite}</p>

    <p class="small">{note}</p>

  </main>

</body>
</html>
""".format(title=esc(p["title"]), desc=esc(desc), url=url, tags="\n".join(tags), names=esc(names),
           equal=equal, venue_line=p["venue_line"], doi_line=doi_line, actions="\n".join(actions),
           abstract=abstract, cite=p["cite"], note=p["note"])


def main():
    for p in PAPERS:
        if p.get("pdf") and not os.path.exists(os.path.join(OUT, p["pdf"])):
            raise SystemExit("missing PDF for %s: papers/%s" % (p["slug"], p["pdf"]))
        path = os.path.join(OUT, p["slug"] + ".html")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(build(p))
        print("wrote papers/%s.html" % p["slug"])


if __name__ == "__main__":
    main()
