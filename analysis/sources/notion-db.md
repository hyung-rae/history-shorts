# 쇼츠 프로젝트

원본: https://app.notion.com/p/e0d4a57c70b14812a2d1e5b2dcce66f6?pvs=204
열람일: 2026-11-04 (KST)

<database url="{{https://app.notion.com/p/e0d4a57c70b14812a2d1e5b2dcce66f6}}" inline="false">
The title of this Database is: 쇼츠 프로젝트
<ancestor-path>
<parent-page url="https://app.notion.com/p/40daeb6ca5a98105ad7bc6ef39a6e4a7" title="한국사 쇼츠 파이프라인"/>
</ancestor-path>
Here are the Database's Data Sources:
You can use the "fetch" tool on the URL of any Data Source to see its full schema configuration.
<data-sources>
<data-source url="{{collection://1064fba1-7b6f-4542-bede-d29337b7cf56}}">
The title of this Data Source is: 쇼츠 프로젝트
The description of this Data Source is: 쇼츠 영상 1편 = 1행. 상태: 자료 수집→사료검증→대본 작업중→대본 검수→영상 작업중→영상 수정→최종 검수→업로드완료 / 보류

Here is the database's configurable state:
Properties with `readOnly: true` are synced or system-managed. Do not try to update their values with page update tools.
<data-source-state>
{"name":"쇼츠 프로젝트","schema":{"userDefined:ID":{"description":"","name":"ID","type":"auto_increment_id"},"근거":{"description":"","name":"근거","type":"text"},"단계":{"description":"","name":"단계","options":[{"color":"gray","description":"","name":"기획","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/MjM3YjJlMmEtNGUzNy00YzI3LWIzNjMtNWVlYjJlZDdlMGM5"},{"color":"purple","description":"","name":"대본","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/NjRmNGQ2ODMtZmIwYi00OGYxLWJmMDUtOGMwYTU4ZmMwMzUy"},{"color":"orange","description":"","name":"영상","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/NmRhZjAxZWMtMjkwMS00NzZlLThhMWUtODhjYzZhMzJhN2Jh"},{"color":"yellow","description":"","name":"최종확인","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/ODg5Yjc5NzEtN2M1My00MWE3LWFmNmMtOGNkZTZhYzI0MDJh"},{"color":"green","description":"","name":"배포","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/NzZlZmEwNDYtMTIwZi00MmMwLTljYTItMzcyMTA0ZTYwZDc3"},{"color":"red","description":"","name":"보류","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Q2ZJPA/ZGY5OThlZmItMjM1Mi00YzQwLTllMDktYTEwMGE5M2IwNjk4"}],"type":"select"},"대본링크":{"description":"","name":"대본링크","type":"url"},"마감일":{"description":"","name":"마감일","querySqlColumns":{"columns":[{"name":"date:마감일:start","sqlType":"TEXT"},{"name":"date:마감일:end","sqlType":"TEXT"},{"name":"date:마감일:is_datetime","sqlType":"INTEGER"}],"usage":"For connections.notion.querySql. Main schema name not queryable."},"type":"date"},"메모":{"description":"","name":"메모","type":"text"},"상태":{"defaultOption":"자료 수집","description":"","groups":{"complete":[{"color":"green","description":"","name":"업로드완료","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/MTI4NDgyOTktZmIzNi00ODQxLThhNTktOTcxZjM3YzBkMTI5"}],"current":[],"future":[],"in_progress":[{"color":"purple","description":"","name":"대본 작업중","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/MzJiOWYyMmUtZTQ5NS00NWQwLWI3ZmEtM2FjZGYxMzU0ODE5"},{"color":"pink","description":"","name":"대본 검수","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/MmI4ZDFmMWUtYzk3YS00MGRlLTk0NDMtZTlmNGFlMTQ0ZmM4"},{"color":"orange","description":"","name":"영상 작업중","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/MjEzNmRmM2MtNzQxOC00M2FlLWJmNzEtZjA2OGRkZDRiMTk0"},{"color":"brown","description":"","name":"영상 수정","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/Mjc2MjU4NWQtMDFjMC00ZTI0LWFmYjctNjE1MTYxMjA0Mjhl"},{"color":"yellow","description":"","name":"최종 검수","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/Y2ZmNmUxMzMtNWJlOS00OWQ0LTkzZDMtZmZiMzY0MGRlOWRh"}],"to_do":[{"color":"gray","description":"","name":"자료 수집","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/Mjk4Nzk1MWEtZTQ0NC00YTJmLWI3YTYtOTJjMmQzOTIwMzE4"},{"color":"blue","description":"","name":"사료검증","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/Yjk1MGFmZTItMGYxYi00Zjk2LThmMjYtMWNjMDZkMDBhNGQz"},{"color":"red","description":"","name":"보류","url":"collectionPropertyOption://1064fba1-7b6f-4542-bede-d29337b7cf56/Yzp4UQ/NDc5Mzk5ZTUtZjhkZC00MDBkLWFhOTEtMjRlOTBiMDNlNjBl"}]},"name":"상태","type":"status"},"생성일":{"description":"","name":"생성일","type":"created_time"},"설화논쟁":{"description":"","name":"설화논쟁","type":"text"},"업로드URL":{"description":"","name":"업로드URL","type":"url"},"영상링크":{"description":"","name":"영상링크","type":"url"},"이름":{"description":"","name":"이름","type":"title"},"주제":{"description":"","name":"주제","type":"text"},"테스트":{"description":"","name":"테스트","type":"checkbox"},"확정사실":{"description":"","name":"확정사실","type":"text"},"훅":{"description":"","name":"훅","type":"text"}},"url":"collection://1064fba1-7b6f-4542-bede-d29337b7cf56"}
</data-source-state>

Here is the SQLite table definition for this data source.
<sqlite-table>
CREATE TABLE IF NOT EXISTS "collection://1064fba1-7b6f-4542-bede-d29337b7cf56" (
	url TEXT UNIQUE,
	createdTime TEXT, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was created.
	"훅" TEXT,
	"메모" TEXT,
	"단계" TEXT, -- one of ["기획", "대본", "영상", "최종확인", "배포", "보류"]
	"영상링크" TEXT,
	"확정사실" TEXT,
	"근거" TEXT,
	"설화논쟁" TEXT,
	"상태" TEXT, -- one of ["자료 수집", "사료검증", "보류", "대본 작업중", "대본 검수", "영상 작업중", "영상 수정", "최종 검수", "업로드완료"] Default: "자료 수집".
	"주제" TEXT,
	"date:마감일:start" TEXT, -- ISO-8601 date or datetime string. Use the expanded property (date:<column_name>:start) to set this value.
	"date:마감일:end" TEXT, -- ISO-8601 date or datetime string, can be empty. Must be NULL if the date is a single date, and must be present if the date is a range. Use the expanded property (date:<column_name>:end) to set this value.
	"date:마감일:is_datetime" INTEGER, -- 1 if the date is a datetime, 0 if it is a date, NULL defaults to 0. Use the expanded property (date:<column_name>:is_datetime) to set this value.
	"대본링크" TEXT,
	"생성일" TEXT NOT NULL, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was created.
	"userDefined:ID" INTEGER,
	"업로드URL" TEXT,
	"테스트" TEXT, -- "__YES__" = true, "__NO__" = false, NULL defaults to false
	"이름" TEXT
)
</sqlite-table>
</data-source>
</data-sources>
Here are the Database's Views:
You can use the "fetch" tool on the URL of any View to see its full configuration.
<views>
<view url="{{view://40daeb6c-a5a9-8188-9e5d-000cf0f845c6}}">
{"cardLayoutMode":"compact","cardSize":"small","dataSourceUrl":"{{collection://1064fba1-7b6f-4542-bede-d29337b7cf56}}","displayProperties":["이름","상태","주제","훅"],"fullWidthProperties":[],"groupBy":{"hideEmptyGroups":false,"property":"단계","propertyType":"select","sort":{"type":"manual"}},"name":"칸반(단계) · 기본","type":"board"}
</view>
</views>
</database>

