from service.v1 import server_members_db_pb2 as _server_members_db_pb2
from service.v1 import users_pb2 as _users_pb2
from shared.v1 import error_pb2 as _error_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ServerMembersGetRequest(_message.Message):
    __slots__ = ("server_id", "exclude_offline")
    SERVER_ID_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_OFFLINE_FIELD_NUMBER: _ClassVar[int]
    server_id: str
    exclude_offline: bool
    def __init__(self, server_id: _Optional[str] = ..., exclude_offline: bool = ...) -> None: ...

class ServerMembersGetResponse(_message.Message):
    __slots__ = ("data", "error")
    DATA_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    data: ServerMembersGetResponseData
    error: _error_pb2.AppError
    def __init__(self, data: _Optional[_Union[ServerMembersGetResponseData, _Mapping]] = ..., error: _Optional[_Union[_error_pb2.AppError, _Mapping]] = ...) -> None: ...

class ServerMembersGetResponseData(_message.Message):
    __slots__ = ("members", "users")
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    members: _containers.RepeatedCompositeFieldContainer[_server_members_db_pb2.ServerMember]
    users: _containers.RepeatedCompositeFieldContainer[_users_pb2.APIUser]
    def __init__(self, members: _Optional[_Iterable[_Union[_server_members_db_pb2.ServerMember, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[_users_pb2.APIUser, _Mapping]]] = ...) -> None: ...
