############################################################################
# This file is part of LImA, a Library for Image Acquisition
#
# Copyright (C) : 2009-2011
# European Synchrotron Radiation Facility
# BP 220, Grenoble 38043
# FRANCE
#
# This is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This software is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, see <http://www.gnu.org/licenses/>.
############################################################################
from tango import DevState
from tango.server import Device, command, device_property

from lima import core
from lima import ueye as UeyeModule
from lima.server import AttrHelper


class Ueye(Device):
    core.DEB_CLASS(core.DebModule.DebModApplication, "LimaCCDs")

    address = device_property(dtype=str, default_value="0", doc="camera id")

    @core.DEB_MEMBER_FUNCT
    def init_device(self):
        Device.init_device(self)
        self.set_state(DevState.ON)

    @command(dtype_in=str, dtype_out=(str,))
    @core.DEB_MEMBER_FUNCT
    def getAttrStringValueList(self, attr_name):
        return AttrHelper.get_attr_string_value_list(self, attr_name)


_UeyeCamera = None
_UeyeInterface = None


def get_control(address="0", **keys):
    global _UeyeCamera, _UeyeInterface
    if _UeyeInterface is None:
        _UeyeCamera = UeyeModule.Camera(int(address))
        _UeyeInterface = UeyeModule.Interface(_UeyeCamera)
    return core.CtControl(_UeyeInterface)


def get_tango_specific_class_n_device():
    return Ueye.TangoClassClass, Ueye
