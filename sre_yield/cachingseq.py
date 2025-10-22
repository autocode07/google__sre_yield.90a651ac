# Copyright 2011-2016 Google Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


class CachingFuncSequence(object):
    def __init__(self, func, length, inc_func=None):
        """
        length: Length of this sequence.
        func: function(index)
        inc_func: function(index, value_of_previous)
        """

        self.func = func
        self.inc_func = inc_func
        self.length = length
        self._cache = {}

    def __getitem__(self, i):
        """TODO: Implement this function"""
        if i < 0 or i >= self.length:
            raise IndexError("Index out of range")
    
        if i in self._cache:
            return self._cache[i]
    
        if self.inc_func is not None and i > 0:
            # Use incremental function with previous value
            prev_value = self[i - 1]  # This will recursively compute if needed
            value = self.inc_func(i, prev_value)
        else:
            # Use direct function
            value = self.func(i)
    
        self._cache[i] = value
        return value

    def __len__(self):
        return self.length

    def __iter__(self):
        for i in range(self.length):
            yield self[i]
