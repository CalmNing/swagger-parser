from typing import List

from pydantic import BaseModel

class MessageTemplateUpdateParam(BaseModel):
    id : str | None = None
    templateId : str | None = None
    messageType : str | None = None
    messageDesc : str | None = None
    timeTypes : str | None = None
    availableChannels : str | None = None
    isDisplay : int | None = None
    isDeleted : int | None = None
    
class MessageRuleUpdateParam(BaseModel):
    id : str 
    sectionId : str 
    notifierIds : List[int] | None = None
    notifier : str | None = None
    timeTypes : str | None = None
    scheduleConf : str | None = None
    selectedChannels : str | None = None
    
class WeatherParam(BaseModel):
    dataSource : str 
    code : str 
    targetTime : int | None = None
    
class WeatherResultVO(BaseModel):
    dayWeather : str | None = None
    nightWeather : str | None = None
    highTemp : str | None = None
    lowTemp : str | None = None
    dayWind : str | None = None
    nightWind : str | None = None
    
class SystemConfigKvVo(BaseModel):
    type : str | None = None
    key : str | None = None
    value : str | None = None
    
class SystemConfigKvSaveOrUpdateParam(BaseModel):
    type : str 
    key : str 
    value : str 
    
class ResponseEntityBoolean(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : bool | None = None
    
class ResponseEntityVoid(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : dict | None = None
    
class CheckUpdateParam(BaseModel):
    appId : str 
    version : str 
    platform : str 
    
class FileDownloadInfo(BaseModel):
    url : str | None = None
    fileName : str | None = None
    fileSize : int | None = None
    fileMD5 : str | None = None
    fileUUID : str | None = None
    
class FilePreviewPostParam(BaseModel):
    sourceFileId : str 
    sourceFileName : str 
    
class FilePreviewPostVO(BaseModel):
    convertStatus : str | None = None
    previewUrl : str | None = None
    errorCode : str | None = None
    errorMsg : str | None = None
    
class UserCustomizeModuleSimpleParam(BaseModel):
    moduleId : str 
    sort : int 
    
class MobileAppModuleQueryParam(BaseModel):
    name : str 
    bigCatalog : str 
    smallCatalog : str 
    queryIcon : bool 
    version : str 
    sysModuleCode : str 
    
class MobileAppModuleVO(BaseModel):
    id : int | None = None
    name : str | None = None
    bigCatalog : str | None = None
    smallCatalog : str | None = None
    type : str | None = None
    sourceFlag : str | None = None
    jumpUrl : str | None = None
    iconBase64 : str | None = None
    sort : int | None = None
    actualModuleId : str | None = None
    
class ResponseEntityListMobileAppModuleVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[MobileAppModuleVO] | None = None
    
class MessageTemplateParam(BaseModel):
    id : int | None = None
    templateId : str | None = None
    messageType : str | None = None
    messageDesc : str | None = None
    timeTypes : str | None = None
    availableChannels : str | None = None
    isDisplay : int | None = None
    isDeleted : int | None = None
    
class MessageTemplatePageQuery(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    id : int | None = None
    templateId : str | None = None
    module : str | None = None
    
class MessagePushTimeConfigVO(BaseModel):
    dayBegin : int | None = None
    dayEnd : int | None = None
    hourBegin : int | None = None
    hourEnd : int | None = None
    
class MessageTemplateVO(BaseModel):
    id : int | None = None
    templateId : str | None = None
    messageType : str | None = None
    messageDesc : str | None = None
    timeTypes : str | None = None
    availableChannels : str | None = None
    defaultChannels : str | None = None
    module : str | None = None
    defaultConfig : MessagePushTimeConfigVO | None = None
    scheduleConf : str | None = None
    
class PageResultMessageTemplateVO(BaseModel):
    total : int | None = None
    items : List[MessageTemplateVO] | None = None
    
class MessageRuleParam(BaseModel):
    templateId : str 
    sectionId : str 
    notifierIds : List[int] | None = None
    notifier : str | None = None
    timeTypes : str | None = None
    scheduleConf : str | None = None
    selectedChannels : str | None = None
    
class MessageTemplateRuleQuery(BaseModel):
    module : str 
    templateId : int | None = None
    sectionId : int 
    
class MessageRuleVO(BaseModel):
    id : int | None = None
    templateId : str | None = None
    resId : int | None = None
    sectionId : int | None = None
    tenantId : int | None = None
    notifierIds : List[int] | None = None
    notifierNames : dict | None = None
    notifier : str | None = None
    timeTypes : str | None = None
    scheduleConf : str | None = None
    selectedChannels : str | None = None
    createdAt : str | None = None
    createdBy : int | None = None
    updatedAt : str | None = None
    updatedBy : int | None = None
    isDeleted : int | None = None
    
class MessageTemplateRuleVO(BaseModel):
    templateVO : MessageTemplateVO | None = None
    ruleVO : MessageRuleVO | None = None
    
class MessageRuleBatchUpdateParam(BaseModel):
    messageRules : List[MessageRuleUpdateParam] 
    
class MessageRuleBatchCreateParam(BaseModel):
    messageRules : List[MessageRuleParam] 
    
class MessagePushLogPageQuery(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    id : int | None = None
    ruleId : int | None = None
    templateId : int | None = None
    resId : int | None = None
    userId : int | None = None
    requestId : int | None = None
    pushTime : str | None = None
    content : str | None = None
    pushStatus : str | None = None
    errorMsg : str | None = None
    
class MessagePushLogVO(BaseModel):
    id : int | None = None
    sectionId : int | None = None
    templateId : int | None = None
    resId : int | None = None
    userId : int | None = None
    requestId : int | None = None
    pushTime : str | None = None
    content : str | None = None
    pushStatus : str | None = None
    errorMsg : str | None = None
    
class PageResultMessagePushLogVO(BaseModel):
    total : int | None = None
    items : List[MessagePushLogVO] | None = None
    
class WebLogoBaseParam(BaseModel):
    platformName : str | None = None
    platformLogoUuid : str | None = None
    loginBgUuid : str | None = None
    loginLogoUuid : str | None = None
    platformIconUuid : str | None = None
    
class AppLogoBaseParam(BaseModel):
    startupLogoUuid : str 
    
class ShortLinkGenerateParam(BaseModel):
    businessType : str 
    paramMap : dict 
    accessPassword : str | None = None
    
class CommonFileinfoVo(BaseModel):
    id : str | None = None
    fileUuid : str | None = None
    thumbUuid : str | None = None
    fileName : str | None = None
    fileSize : int | None = None
    createdAt : int | None = None
    
class KnowledgeUpdateParam(BaseModel):
    title : str 
    knowledgeCatalogId : int 
    rangeIds : List[int] | None = None
    topStatus : int 
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    id : int 
    
class TopRecordParam(BaseModel):
    id : int 
    type : int 
    
class KnowledgePageParam(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    readStatus : int | None = None
    searchWord : str | None = None
    knowledgeCatalogId : int 
    
class KnowledgePageVO(BaseModel):
    id : int | None = None
    title : str | None = None
    issueDate : str | None = None
    issueUserName : str | None = None
    topStatus : int | None = None
    readStatus : int | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    
class PageResultKnowledgePageVO(BaseModel):
    total : int | None = None
    items : List[KnowledgePageVO] | None = None
    
class KnowledgeFilePageParam(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    readStatus : int | None = None
    searchWord : str | None = None
    knowledgeCatalogId : int | None = None
    startTime : int | None = None
    endTime : int | None = None
    
class ExchangeSortParam(BaseModel):
    sourceId : int | None = None
    targetId : int | None = None
    
class KnowledgeCatalogCreateParam(BaseModel):
    name : str 
    
class KnowledgeCreateParam(BaseModel):
    title : str 
    knowledgeCatalogId : int 
    rangeIds : List[int] | None = None
    topStatus : int 
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    
class IotDeviceRelationRequest(BaseModel):
    deviceId : int 
    resId : List[int] 
    
class DeviceFieldVO(BaseModel):
    key : str | None = None
    name : str | None = None
    sort : int | None = None
    required : bool | None = None
    
class DeviceFieldVauleVO(BaseModel):
    key : str | None = None
    value : str | None = None
    
class IotDeviceResponse(BaseModel):
    id : int | None = None
    name : str | None = None
    iotType : str | None = None
    iotTypeName : str | None = None
    platform : str | None = None
    platformName : str | None = None
    extAttribute : List[DeviceFieldVauleVO] | None = None
    extField : List[DeviceFieldVO] | None = None
    sort : float | None = None
    configId : int | None = None
    remark : str | None = None
    updatedBy : str | None = None
    updatedAt : str | None = None
    
class ResponseEntityListIotDeviceResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[IotDeviceResponse] | None = None
    
class IotDeviceLubanIotResponse(BaseModel):
    platformUrl : str | None = None
    displayUrl : str | None = None
    resId : str | None = None
    
class ResponseEntityListIotDeviceLubanIotResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[IotDeviceLubanIotResponse] | None = None
    
class IotDevicePageRequest(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    name : str | None = None
    iotType : str | None = None
    platform : str | None = None
    
class PageResultIotDeviceResponse(BaseModel):
    total : int | None = None
    items : List[IotDeviceResponse] | None = None
    
class ResponseEntityPageResultIotDeviceResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : PageResultIotDeviceResponse | None = None
    
class IotDeviceUpdateRequest(BaseModel):
    name : str 
    iotType : str 
    platform : str 
    attribute : List[DeviceFieldVauleVO] 
    configId : int 
    remark : str | None = None
    id : int 
    
class CheckConfigVO(BaseModel):
    iotType : str 
    platform : str 
    extAttribute : List[DeviceFieldVauleVO] 
    
class IotDeviceAddRequest(BaseModel):
    name : str 
    iotType : str 
    platform : str 
    attribute : List[DeviceFieldVauleVO] 
    configId : int 
    remark : str | None = None
    
class IotDeviceConfigUpdateRequest(BaseModel):
    iotType : str | None = None
    iotTypeName : str | None = None
    platform : str | None = None
    platformName : str | None = None
    extField : List[DeviceFieldVO] | None = None
    isConfigurable : int | None = None
    remark : str | None = None
    id : int 
    
class IotDeviceConfigPageRequest(BaseModel):
    iotType : str | None = None
    platform : str | None = None
    
class IotDeviceConfigResponse(BaseModel):
    id : int | None = None
    iotType : str | None = None
    iotTypeName : str | None = None
    platform : str | None = None
    platformName : str | None = None
    extField : List[DeviceFieldVO] | None = None
    isConfigurable : int | None = None
    remark : str | None = None
    sort : float | None = None
    
class ResponseEntityListIotDeviceConfigResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[IotDeviceConfigResponse] | None = None
    
class IotDeviceConfigAddRequest(BaseModel):
    iotType : str | None = None
    iotTypeName : str | None = None
    platform : str | None = None
    platformName : str | None = None
    extField : List[DeviceFieldVO] | None = None
    isConfigurable : int | None = None
    remark : str | None = None
    
class PreviewParam(BaseModel):
    fileId : str 
    fileName : str 
    targetType : int | None = None
    
class FilePreviewUrlVO(BaseModel):
    fileId : str | None = None
    status : int | None = None
    previewUrl : str | None = None
    
class ViewParam(BaseModel):
    uuid : str | None = None
    fileName : str | None = None
    viewMode : int | None = None
    
class FileAddressInfoVO(BaseModel):
    uuid : str | None = None
    address : str | None = None
    status : bool | None = None
    msg : str | None = None
    
class FileUploadUrlParam(BaseModel):
    fileName : str 
    fileMd5 : str 
    fileSize : int 
    isPublicVisit : bool | None = None
    
class FileUploadUrlVO(BaseModel):
    fastUploadFinish : bool | None = None
    fileId : str | None = None
    uploadUrl : str | None = None
    fileName : str 
    fileMd5 : str 
    fileSize : int 
    requestHeaders : dict | None = None
    uploadId : str | None = None
    
class FileTaskResVO(BaseModel):
    taskId : str | None = None
    status : str | None = None
    errorCode : str | None = None
    errorMsg : str | None = None
    downloadUrl : str | None = None
    
class FileDownloadUrlParam(BaseModel):
    fileId : str 
    fileName : str | None = None
    responseHeaderMap : dict | None = None
    
class FileDownloadUrlVO(BaseModel):
    fileId : str | None = None
    fileMd5 : str 
    fileSize : int 
    downloadUrl : str | None = None
    
class VideoCompressRequest(BaseModel):
    fileIds : List[str] 
    fileNames : List[str] 
    targetFormat : str 
    dpi : str | None = None
    fps : str | None = None
    bps : str | None = None
    useRawFileIfNotFinish : bool | None = None
    
class VideoCompress(BaseModel):
    fileId : str | None = None
    url : str | None = None
    
class PicThumbnailRequest(BaseModel):
    fileIds : List[str] 
    fileNames : dict | None = None
    targetFormat : str 
    targetWeight : int | None = None
    targetHeight : int | None = None
    useRawFileIfNotFinish : bool 
    
class PicThumbnail(BaseModel):
    fileId : str | None = None
    url : str | None = None
    
class GroupTaskQuery(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    type : str 
    groupKey : str 
    states : List[int] | None = None
    
class TaskStateVo(BaseModel):
    id : str | None = None
    state : int | None = None
    process : int | None = None
    
class GroupTaskQuerySimple(BaseModel):
    type : str 
    groupKey : str 
    
class ResponseEntityInteger(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : int | None = None
    
class TaskInfoParam(BaseModel):
    id : str | None = None
    type : str 
    groupKey : str | None = None
    data : dict | None = None
    
class ResponseEntityString(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : str | None = None
    
class ResponseEntityListString(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[str] | None = None
    
class WorkbenchReceiver(BaseModel):
    receiverId : str 
    contact : str 
    
class AnnounceInfoUpdateParam(BaseModel):
    title : str 
    issueStatus : int 
    timingIssueDate : str | None = None
    announceCatalogId : int 
    invalidDate : str | None = None
    rangeIds : List[int] 
    topStatus : int 
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    id : int 
    
class AnnounceInfoPageParam(BaseModel):
    pageNum : int | None = None
    pageSize : int | None = None
    includeTotal : bool | None = None
    readStatus : int | None = None
    announceCatalogId : int | None = None
    searchWord : str | None = None
    searchType : int | None = None
    
class AnnounceInfoPageVO(BaseModel):
    id : str | None = None
    title : str | None = None
    issueStatus : int | None = None
    issueDate : str | None = None
    issueUserName : str | None = None
    announceCatalogName : str | None = None
    announceCatalogId : int | None = None
    topStatus : int | None = None
    unReadCount : int | None = None
    readCount : int | None = None
    readStatus : int | None = None
    contentStatus : int | None = None
    hrefLink : str | None = None
    
class PageResultAnnounceInfoPageVO(BaseModel):
    total : int | None = None
    items : List[AnnounceInfoPageVO] | None = None
    
class AnnounceCatalogCreateParam(BaseModel):
    name : str 
    
class AnnounceInfoCreateParam(BaseModel):
    title : str 
    issueStatus : int 
    timingIssueDate : str | None = None
    announceCatalogId : int 
    invalidDate : str | None = None
    rangeIds : List[int] 
    topStatus : int 
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    
class WorkBenchTodoVO(BaseModel):
    id : str 
    businessType : str 
    businessId : str 
    moduleName : str | None = None
    moduleIcon : str | None = None
    type : int 
    title : str 
    todoStatus : str 
    resId : str 
    sectionId : str | None = None
    sectionName : str | None = None
    projectName : str | None = None
    creator : str | None = None
    createTime : int | None = None
    requireCompleteTime : int | None = None
    delay : int | None = None
    processStatus : str | None = None
    extend : dict | None = None
    
class TodoCountVO(BaseModel):
    businessType : str 
    todoCount : int 
    doneCount : int 
    totalCount : int 
    
class ProjectInfo(BaseModel):
    projectId : str 
    projectName : str | None = None
    
class WorkBenchMessageVO(BaseModel):
    id : str 
    businessType : str 
    businessId : str 
    moduleName : str | None = None
    moduleIcon : str | None = None
    title : str 
    body : str 
    readStatus : str 
    resId : str 
    sectionId : str | None = None
    sectionName : str | None = None
    projectName : str | None = None
    noticeTime : int | None = None
    extend : dict | None = None
    processStatus : str | None = None
    
class WorkBenchCopyVO(BaseModel):
    id : str 
    businessType : str 
    businessId : str 
    moduleName : str | None = None
    moduleIcon : str | None = None
    title : str 
    readStatus : str 
    resId : str 
    projectName : str | None = None
    sectionId : str | None = None
    sectionName : str | None = None
    creator : str | None = None
    createTime : int | None = None
    processStatus : str | None = None
    extend : dict | None = None
    type : int 
    requireCompleteTime : int | None = None
    delay : int | None = None
    
class WeatherForecasts(BaseModel):
    textDay : str | None = None
    textNight : str | None = None
    high : str | None = None
    low : str | None = None
    wcDay : str | None = None
    wdDay : str | None = None
    wcNight : str | None = None
    wdNight : str | None = None
    date : str | None = None
    week : str | None = None
    
class WeatherLocation(BaseModel):
    id : str | None = None
    name : str | None = None
    country : str | None = None
    province : str | None = None
    city : str | None = None
    
class WeatherNow(BaseModel):
    text : str | None = None
    temp : str | None = None
    feelsLike : str | None = None
    rh : str | None = None
    windClass : str | None = None
    windDir : str | None = None
    
class SystemEnvContext(BaseModel):
    deployType : str | None = None
    serverTime : str | None = None
    productVersion : str | None = None
    
class SystemVersionItemDO(BaseModel):
    subTitle : str | None = None
    subContent : List[str] | None = None
    
class CopyrightVO(BaseModel):
    recordNo : str | None = None
    copyright : str | None = None
    
class WebConfigVO(BaseModel):
    platformName : str | None = None
    platformLogoInfo : FileDownloadInfo | None = None
    loginBgInfo : FileDownloadInfo | None = None
    loginLogoInfo : FileDownloadInfo | None = None
    platformIconInfo : FileDownloadInfo | None = None
    disableFunctionLists : List[str] | None = None
    copyrightInfo : CopyrightVO | None = None
    
class AppConfigVO(BaseModel):
    startupLogoInfo : FileDownloadInfo | None = None
    disableFunctionLists : List[str] | None = None
    copyrightInfo : CopyrightVO | None = None
    
class ResponseEntityAppConfigVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : AppConfigVO | None = None
    
class UpgradePackageMgrDTO(BaseModel):
    id : int | None = None
    appId : str | None = None
    versionDesc : str | None = None
    version : str | None = None
    versionLong : int | None = None
    pkgDownloadUrl : str | None = None
    pkgName : str | None = None
    pkgSize : int | None = None
    createdBy : int | None = None
    createdAt : str | None = None
    updatedBy : int | None = None
    updatedAt : str | None = None
    isDeleted : int | None = None
    platform : str | None = None
    isStdPkg : int | None = None
    
class ProcessTypeVO(BaseModel):
    id : int | None = None
    name : str 
    key : str 
    businessTypeId : str 
    pid : int | None = None
    dataType : int | None = None
    type : int | None = None
    sysModuleCode : str 
    appType : int 
    description : str | None = None
    enable : int 
    sort : int 
    jsonMap : dict 
    
class ResponseEntityListProcessTypeVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[ProcessTypeVO] | None = None
    
class UserCustomizeModuleVO(BaseModel):
    id : int | None = None
    name : str | None = None
    bigCatalog : str | None = None
    smallCatalog : str | None = None
    type : str | None = None
    sourceFlag : str | None = None
    jumpUrl : str | None = None
    iconBase64 : str | None = None
    sort : int | None = None
    actualModuleId : str | None = None
    hasPermission : bool | None = None
    
class AuthProjectVO(BaseModel):
    id : str | None = None
    name : str | None = None
    
class ResponseEntityListAuthProjectVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[AuthProjectVO] | None = None
    
class KnowledgeVO(BaseModel):
    id : int | None = None
    title : str | None = None
    rangeIds : List[int] | None = None
    topStatus : int | None = None
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    issueUserName : str | None = None
    issueDate : str | None = None
    
class KnowledgeCatalogVO(BaseModel):
    id : int | None = None
    type : int | None = None
    name : str | None = None
    
class KnowledgeCatalogDetailVO(BaseModel):
    name : str 
    id : int 
    type : int 
    
class ResponseEntityListLong(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[int] | None = None
    
class ResponseEntityIotDeviceResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : IotDeviceResponse | None = None
    
class ResponseEntityIotDeviceConfigResponse(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : IotDeviceConfigResponse | None = None
    
class TasInfoVO(BaseModel):
    id : str | None = None
    type : str | None = None
    createBy : str | None = None
    state : int | None = None
    process : int | None = None
    errMsg : str | None = None
    result : dict | None = None
    
class ResponseEntityTaskStateVo(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : TaskStateVo | None = None
    
class WorkBenchMyMessageVO(BaseModel):
    id : int | None = None
    requestId : int | None = None
    receiverId : str | None = None
    success : bool | None = None
    msg : str | None = None
    createdAt : str | None = None
    
class ResponseEntityMapStringString(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : dict | None = None
    
class AnnounceInfoVO(BaseModel):
    id : str | None = None
    rangeIds : List[int] | None = None
    title : str | None = None
    issueStatus : int | None = None
    issueUserName : str | None = None
    issueDate : str | None = None
    timingIssueDate : str | None = None
    announceCatalogId : int | None = None
    announceCatalogName : str | None = None
    invalidDate : str | None = None
    topStatus : int | None = None
    invalidTopDay : int | None = None
    hrefLink : str | None = None
    content : str | None = None
    attachmentFiles : List[CommonFileinfoVo] | None = None
    
class AnnounceCatalogVO(BaseModel):
    id : str | None = None
    type : int | None = None
    name : str | None = None
    
class ResponseEntityListSystemConfigKvVo(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[SystemConfigKvVo] | None = None
    
class CheckUpdateResult(BaseModel):
    packageDownloadInfo : FileDownloadInfo | None = None
    version : str | None = None
    description : str | None = None
    publishTime : str | None = None
    forced : bool | None = None
    degrade : bool | None = None
    
class ResponseEntityCheckUpdateResult(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : CheckUpdateResult | None = None
    
class UserCustomizeModuleParam(BaseModel):
    moduleInfos : List[UserCustomizeModuleSimpleParam] | None = None
    
class PageResultVOTaskStateVo(BaseModel):
    total : int | None = None
    items : List[TaskStateVo] | None = None
    
class ResponseEntityPageResultVOTaskStateVo(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : PageResultVOTaskStateVo | None = None
    
class WorkbenchBatchSendMessageParam(BaseModel):
    requestId : int 
    templateId : str 
    callBackUrl : str | None = None
    receivers : List[WorkbenchReceiver] 
    msgPayload : dict 
    
class PageResultWorkBenchTodoVO(BaseModel):
    total : int | None = None
    items : List[WorkBenchTodoVO] | None = None
    
class ProjectAndBussinessTypeVO(BaseModel):
    projects : List[ProjectInfo] 
    businessTypes : List[str] 
    
class PageResultWorkBenchMessageVO(BaseModel):
    total : int | None = None
    items : List[WorkBenchMessageVO] | None = None
    
class PageResultWorkBenchCopyVO(BaseModel):
    total : int | None = None
    items : List[WorkBenchCopyVO] | None = None
    
class WeatherAllResultVO(BaseModel):
    location : WeatherLocation | None = None
    now : WeatherNow | None = None
    forecasts : List[WeatherForecasts] | None = None
    
class ResponseEntitySystemEnvContext(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : SystemEnvContext | None = None
    
class SystemVersionDO(BaseModel):
    version : str | None = None
    updateTime : str | None = None
    content : List[SystemVersionItemDO] | None = None
    
class ResponseEntityWebConfigVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : WebConfigVO | None = None
    
class ResponseEntityListUpgradePackageMgrDTO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[UpgradePackageMgrDTO] | None = None
    
class ResponseEntityTasInfoVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : TasInfoVO | None = None
    
class ResponseEntityListWorkBenchMyMessageVO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[WorkBenchMyMessageVO] | None = None
    
class ResponseEntityListSystemVersionDO(BaseModel):
    code : int | None = None
    msg : str | None = None
    success : bool | None = None
    data : List[SystemVersionDO] | None = None
    
